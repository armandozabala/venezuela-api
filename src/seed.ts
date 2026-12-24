import { PrismaClient } from '@prisma/client';
import fs from 'fs';
import path from 'path';

const prisma = new PrismaClient();

async function main() {
  console.log('Seeding database...');

  const dataDir = path.join(__dirname, '../data');

  // 1. Leer archivos JSON
  const states = JSON.parse(fs.readFileSync(path.join(dataDir, 'states.json'), 'utf-8'));
  const municipalities = JSON.parse(fs.readFileSync(path.join(dataDir, 'municipalities.json'), 'utf-8'));
  const cities = JSON.parse(fs.readFileSync(path.join(dataDir, 'cities.json'), 'utf-8'));
  const parishes = JSON.parse(fs.readFileSync(path.join(dataDir, 'parishes.json'), 'utf-8'));
  const images = JSON.parse(fs.readFileSync(path.join(dataDir, 'images.json'), 'utf-8'));
  const attractions = JSON.parse(fs.readFileSync(path.join(dataDir, 'attractions.json'), 'utf-8'));
  const dishes = JSON.parse(fs.readFileSync(path.join(dataDir, 'dishes.json'), 'utf-8'));
  const traditions = JSON.parse(fs.readFileSync(path.join(dataDir, 'traditions.json'), 'utf-8'));

  // 2. Insertar / Actualizar Estados
  console.log(`Upserting ${states.length} states...`);
  for (const s of states) {
    const img = images.find((i: any) => i.state_id === s.id || i.state === s.name);
    const coverUrl = s.cover_image_url || (img ? img.url : null);

    await prisma.state.upsert({
      where: { id: s.id },
      update: {
        name: s.name,
        capital: s.capital,
        iso_code: s.iso_code ?? null,
        cover_image_url: coverUrl,
        description: s.description,
        surface: s.surface,
        population: s.population,
        phone_prefix: s.phone_prefix,
        region: s.region,
        latitude: s.latitude ?? null,
        longitude: s.longitude ?? null,
        geographic_location: s.geographic_location ?? null,
        climate: s.climate ?? null,
        economy: s.economy ?? null,
      },
      create: {
        id: s.id,
        name: s.name,
        capital: s.capital,
        iso_code: s.iso_code ?? null,
        cover_image_url: coverUrl,
        description: s.description,
        surface: s.surface,
        population: s.population,
        phone_prefix: s.phone_prefix,
        region: s.region,
        latitude: s.latitude ?? null,
        longitude: s.longitude ?? null,
        geographic_location: s.geographic_location ?? null,
        climate: s.climate ?? null,
        economy: s.economy ?? null,
      },
    });
  }

  // 3. Insertar Municipios
  console.log(`Inserting ${municipalities.length} municipalities...`);
  await prisma.municipality.createMany({
    data: municipalities.map((m: any) => ({
      id: m.id,
      name: m.name,
      state_id: m.state_id,
    })),
    skipDuplicates: true,
  });

  // 4. Insertar Ciudades
  console.log(`Inserting ${cities.length} cities...`);
  await prisma.city.createMany({
    data: cities.map((c: any) => ({
      id: c.id,
      name: c.name,
      state_id: c.state_id,
    })),
    skipDuplicates: true,
  });

  // 5. Insertar Parroquias
  console.log(`Inserting ${parishes.length} parishes...`);
  const chunkSize = 1000;
  for (let i = 0; i < parishes.length; i += chunkSize) {
    const chunk = parishes.slice(i, i + chunkSize);
    await prisma.parish.createMany({
      data: chunk.map((p: any) => ({
        id: p.id,
        name: p.name,
        municipality_id: p.municipality_id,
      })),
      skipDuplicates: true,
    });
  }

  // 6. Reemplazar Imágenes de estados (idempotente)
  console.log(`Inserting ${images.length} images...`);
  await prisma.locationImage.deleteMany({ where: { location_type: 'State' } });
  await prisma.locationImage.createMany({
    data: images.map((img: any) => ({
      url: img.url,
      location_type: 'State',
      state_id: img.state_id,
      description: img.description || `Lugar representativo del estado ${img.state}`,
      author_credit: img.author_credit || 'Wikimedia Commons',
    })),
  });

  // 7. Reemplazar Lugares Turísticos (idempotente)
  console.log(`Inserting ${attractions.length} tourist attractions...`);
  await prisma.touristAttraction.deleteMany({});
  await prisma.touristAttraction.createMany({
    data: attractions.map((a: any) => ({
      name: a.name,
      description: a.description,
      category: a.category ?? null,
      location: a.location ?? null,
      latitude: a.latitude ?? null,
      longitude: a.longitude ?? null,
      images: a.images ?? null,
      state_id: a.state_id,
    })),
  });

  // 8. Reemplazar Comidas Típicas (idempotente)
  console.log(`Inserting ${dishes.length} typical dishes...`);
  await prisma.typicalDish.deleteMany({});
  await prisma.typicalDish.createMany({
    data: dishes.map((d: any) => ({
      name: d.name,
      description: d.description,
      ingredients: d.ingredients ?? null,
      image_url: d.image_url ?? null,
      state_id: d.state_id,
    })),
  });

  // 9. Reemplazar Tradiciones (idempotente)
  console.log(`Inserting ${traditions.length} traditions...`);
  await prisma.tradition.deleteMany({});
  await prisma.tradition.createMany({
    data: traditions.map((t: any) => ({
      name: t.name,
      description: t.description,
      date_or_season: t.date_or_season ?? null,
      state_id: t.state_id,
    })),
  });

  // 10. País (Venezuela)
  const country = JSON.parse(fs.readFileSync(path.join(dataDir, 'country.json'), 'utf-8'));
  console.log('Upserting country info (Venezuela)...');
  await prisma.country.upsert({
    where: { name: country.name },
    update: {
      official_name: country.official_name,
      description: country.description,
      capital: country.capital,
      surface: country.surface,
      population: country.population,
      languages: JSON.stringify(country.languages),
      time_zone: country.time_zone,
      currency: country.currency,
      currency_code: country.currency_code,
      currency_symbol: country.currency_symbol,
      iso_code: country.iso_code,
      internet_domain: country.internet_domain,
      phone_prefix: country.phone_prefix,
      radio_prefix: country.radio_prefix,
      aircraft_prefix: country.aircraft_prefix,
      sub_region: country.sub_region,
      region: country.region,
      borders: JSON.stringify(country.borders),
      flags: JSON.stringify(country.flags),
      national_flower: country.national_flower,
      national_tree: country.national_tree,
      national_bird: country.national_bird,
      national_anthem: country.national_anthem,
    },
    create: {
      name: country.name,
      official_name: country.official_name,
      description: country.description,
      capital: country.capital,
      surface: country.surface,
      population: country.population,
      languages: JSON.stringify(country.languages),
      time_zone: country.time_zone,
      currency: country.currency,
      currency_code: country.currency_code,
      currency_symbol: country.currency_symbol,
      iso_code: country.iso_code,
      internet_domain: country.internet_domain,
      phone_prefix: country.phone_prefix,
      radio_prefix: country.radio_prefix,
      aircraft_prefix: country.aircraft_prefix,
      sub_region: country.sub_region,
      region: country.region,
      borders: JSON.stringify(country.borders),
      flags: JSON.stringify(country.flags),
      national_flower: country.national_flower,
      national_tree: country.national_tree,
      national_bird: country.national_bird,
      national_anthem: country.national_anthem,
    },
  });

  // 11. Regiones
  const regions = JSON.parse(fs.readFileSync(path.join(dataDir, 'regions.json'), 'utf-8'));
  console.log(`Inserting ${regions.length} regions...`);
  await prisma.region.deleteMany({});
  await prisma.region.createMany({
    data: regions.map((r: any) => ({
      name: r.name,
      description: r.description,
      states_list: JSON.stringify(r.states_list),
    })),
  });

  // 12. Aeropuertos
  const airports = JSON.parse(fs.readFileSync(path.join(dataDir, 'airports.json'), 'utf-8'));
  console.log(`Inserting ${airports.length} airports...`);
  await prisma.airport.deleteMany({});
  await prisma.airport.createMany({
    data: airports.map((a: any) => ({
      name: a.name,
      iata_code: a.iata_code ?? null,
      icao_code: a.icao_code ?? null,
      type: a.type ?? null,
      latitude: a.latitude ?? null,
      longitude: a.longitude ?? null,
      state_id: a.state_id ?? null,
    })),
  });

  // 13. Presidentes
  const presidents = JSON.parse(fs.readFileSync(path.join(dataDir, 'presidents.json'), 'utf-8'));
  console.log(`Inserting ${presidents.length} presidents...`);
  await prisma.president.deleteMany({});
  await prisma.president.createMany({
    data: presidents.map((p: any) => ({
      name: p.name,
      last_name: p.last_name ?? null,
      description: p.description ?? null,
      start_date: p.start_date ? new Date(p.start_date) : null,
      end_date: p.end_date ? new Date(p.end_date) : null,
      period: p.period ?? null,
      political_party: p.political_party ?? null,
      image_url: p.image_url ?? null,
      state_id: p.state_id ?? null,
    })),
  });

  // 14. Áreas Naturales / Parques Nacionales
  const naturalAreas = JSON.parse(fs.readFileSync(path.join(dataDir, 'natural_areas.json'), 'utf-8'));
  console.log(`Inserting ${naturalAreas.length} natural areas...`);
  await prisma.naturalArea.deleteMany({});
  await prisma.naturalArea.createMany({
    data: naturalAreas.map((n: any) => ({
      name: n.name,
      category: n.category,
      description: n.description,
      surface_km2: n.surface_km2 ?? null,
      year_created: n.year_created ?? null,
      latitude: n.latitude ?? null,
      longitude: n.longitude ?? null,
      states_list: JSON.stringify(n.states_list),
      image_url: n.image_url ?? null,
    })),
  });

  // 15. Días Feriados
  const holidays = JSON.parse(fs.readFileSync(path.join(dataDir, 'holidays.json'), 'utf-8'));
  console.log(`Inserting ${holidays.length} holidays...`);
  await prisma.holiday.deleteMany({});
  await prisma.holiday.createMany({
    data: holidays.map((h: any) => ({
      name: h.name,
      date: h.date,
      type: h.type,
      description: h.description,
    })),
  });

  console.log('Seeding finished successfully!');
}

main()
  .then(async () => {
    await prisma.$disconnect();
  })
  .catch(async (e) => {
    console.error(e);
    await prisma.$disconnect();
    process.exit(1);
  });
