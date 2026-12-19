import Fastify from 'fastify';
import cors from '@fastify/cors';
import { PrismaClient } from '@prisma/client';
import fs from 'fs';
import path from 'path';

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
      traditions: true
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

export default app;
