import Fastify from 'fastify';
import cors from '@fastify/cors';
import { PrismaClient } from '@prisma/client';
import fs from 'fs';
import path from 'path';
import crypto from 'crypto';

const app = Fastify({
  logger: true
});

const prisma = new PrismaClient();

app.register(cors, {
  origin: '*'
});

// Ruta raíz — sirve la página HTML de documentación
app.get('/', async (request, reply) => {
  const htmlPath = path.join(__dirname, 'docs.html');
  const html = fs.readFileSync(htmlPath, 'utf-8');
  reply.type('text/html').send(html);
});

// Ruta básica para chequear salud
app.get('/health', async (request, reply) => {
  return { status: 'ok', message: 'Venezuela API is running' };
});

// Endpoints para Estados
app.get('/api/states', async (request, reply) => {
  const states = await prisma.state.findMany({
    include: {
      images: true,
      tourist_attractions: true,
      typical_dishes: true,
      traditions: true
    }
  });
  return states;
});

app.get('/api/states/:id', async (request, reply) => {
  const { id } = request.params as { id: string };
  const state = await prisma.state.findUnique({
    where: { id: parseInt(id) },
    include: {
      images: true,
      cities: true,
      municipalities: true,
      tourist_attractions: true,
      typical_dishes: true,
      traditions: true,
      airports: true,
      presidents: true
    }
  });
  if (!state) return reply.status(404).send({ error: 'Estado no encontrado' });
  return state;
});

// Endpoints para Lugares Turísticos
app.get('/api/attractions', async (request, reply) => {
  const { state_id } = request.query as { state_id?: string };
  const attractions = await prisma.touristAttraction.findMany({
    where: state_id ? { state_id: parseInt(state_id) } : undefined,
    include: { state: { select: { id: true, name: true, capital: true } } }
  });
  return attractions;
});

// Endpoints para Comidas Típicas
app.get('/api/dishes', async (request, reply) => {
  const { state_id } = request.query as { state_id?: string };
  const dishes = await prisma.typicalDish.findMany({
    where: state_id ? { state_id: parseInt(state_id) } : undefined,
    include: { state: { select: { id: true, name: true, capital: true } } }
  });
  return dishes;
});

// Endpoints para Tradiciones
app.get('/api/traditions', async (request, reply) => {
  const { state_id } = request.query as { state_id?: string };
  const traditions = await prisma.tradition.findMany({
    where: state_id ? { state_id: parseInt(state_id) } : undefined,
    include: { state: { select: { id: true, name: true, capital: true } } }
  });
  return traditions;
});

// Endpoints para Ciudades
app.get('/api/cities', async (request, reply) => {
  const cities = await prisma.city.findMany({
    take: 50,
    include: { state: true }
  });
  return cities;
});

app.get('/api/cities/:id', async (request, reply) => {
  const { id } = request.params as { id: string };
  const city = await prisma.city.findUnique({
    where: { id: parseInt(id) },
    include: { state: true, images: true }
  });
  if (!city) return reply.status(404).send({ error: 'Ciudad no encontrada' });
  return city;
});

// Buscador
app.get('/api/search', async (request, reply) => {
  const { q } = request.query as { q: string };
  if (!q) return reply.status(400).send({ error: 'Falta el parámetro q' });

  const [states, cities, attractions, dishes, traditions] = await Promise.all([
    prisma.state.findMany({
      where: { name: { contains: q } }
    }),
    prisma.city.findMany({
      where: { name: { contains: q } },
      take: 10
    }),
    prisma.touristAttraction.findMany({
      where: { name: { contains: q } },
      take: 10
    }),
    prisma.typicalDish.findMany({
      where: { name: { contains: q } },
      take: 10
    }),
    prisma.tradition.findMany({
      where: { name: { contains: q } },
      take: 10
    })
  ]);

  return { states, cities, attractions, dishes, traditions };
});

// Información general de Venezuela
app.get('/api/country', async (request, reply) => {
  const country = await prisma.country.findFirst();
  if (!country) return reply.status(404).send({ error: 'Información del país no encontrada' });
  return {
    ...country,
    languages: JSON.parse(country.languages),
    borders: JSON.parse(country.borders),
    flags: JSON.parse(country.flags)
  };
});

// Regiones de Venezuela
app.get('/api/regions', async () => {
  const regions = await prisma.region.findMany();
  return regions.map((r) => ({ ...r, states_list: JSON.parse(r.states_list) }));
});

app.get('/api/regions/:id', async (request, reply) => {
  const { id } = request.params as { id: string };
  const region = await prisma.region.findUnique({ where: { id: parseInt(id) } });
  if (!region) return reply.status(404).send({ error: 'Región no encontrada' });
  return { ...region, states_list: JSON.parse(region.states_list) };
});

// Aeropuertos
app.get('/api/airports', async (request) => {
  const { state_id, type } = request.query as { state_id?: string; type?: string };
  return prisma.airport.findMany({
    where: {
      ...(state_id ? { state_id: parseInt(state_id) } : {}),
      ...(type ? { type } : {})
    },
    include: { state: { select: { id: true, name: true, capital: true } } }
  });
});

app.get('/api/airports/:id', async (request, reply) => {
  const { id } = request.params as { id: string };
  const airport = await prisma.airport.findUnique({
    where: { id: parseInt(id) },
    include: { state: { select: { id: true, name: true, capital: true } } }
  });
  if (!airport) return reply.status(404).send({ error: 'Aeropuerto no encontrado' });
  return airport;
});

// Presidentes
app.get('/api/presidents', async (request) => {
  const { state_id } = request.query as { state_id?: string };
  return prisma.president.findMany({
    where: state_id ? { state_id: parseInt(state_id) } : undefined,
    include: { state: { select: { id: true, name: true } } }
  });
});

app.get('/api/presidents/:id', async (request, reply) => {
  const { id } = request.params as { id: string };
  const president = await prisma.president.findUnique({
    where: { id: parseInt(id) },
    include: { state: { select: { id: true, name: true } } }
  });
  if (!president) return reply.status(404).send({ error: 'Presidente no encontrado' });
  return president;
});

// Áreas Naturales / Parques Nacionales
app.get('/api/natural-areas', async (request) => {
  const { category } = request.query as { category?: string };
  const areas = await prisma.naturalArea.findMany({
    where: category ? { category } : undefined
  });
  return areas.map((a) => ({ ...a, states_list: JSON.parse(a.states_list) }));
});

app.get('/api/natural-areas/:id', async (request, reply) => {
  const { id } = request.params as { id: string };
  const area = await prisma.naturalArea.findUnique({ where: { id: parseInt(id) } });
  if (!area) return reply.status(404).send({ error: 'Área natural no encontrada' });
  return { ...area, states_list: JSON.parse(area.states_list) };
});

// Días Feriados Nacionales
app.get('/api/holidays', async (request) => {
  const { type } = request.query as { type?: string };
  return prisma.holiday.findMany({
    where: type ? { type } : undefined
  });
});

// Contador de visitas únicas por IP (con hash SHA-256)
app.get('/api/visits', async (request) => {
  const forwarded = request.headers['x-forwarded-for'];
  const rawIp = Array.isArray(forwarded)
    ? forwarded[0]
    : (typeof forwarded === 'string' ? forwarded.split(',')[0].trim() : request.ip);
  const ipHash = crypto.createHash('sha256').update(rawIp || 'unknown').digest('hex');

  await prisma.siteVisit.upsert({
    where: { ip_hash: ipHash },
    update: {},
    create: { ip_hash: ipHash }
  });

  const visits = await prisma.siteVisit.count();
  return { visits };
});

export default app;
