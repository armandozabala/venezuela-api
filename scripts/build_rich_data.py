import json
import os
import time
import urllib.request
import urllib.parse

# Script para enriquecer los 24 estados de Venezuela con información completa:
# descripción mejorada, ubicación geográfica, coordenadas, clima, economía,
# lugares turísticos, comidas típicas, tradiciones y múltiples fotos reales de Wikipedia/Wikimedia.

HEADERS = {
    "User-Agent": "VenezuelaAPI-DataEnricher/1.0 (https://github.com/venezuela-api; contact@venezuela-api.local)"
}

def fetch_wiki_image(title: str) -> str | None:
    """Obtiene la imagen principal (thumbnail 960px) de un artículo de Wikipedia en español."""
    try:
        params = urllib.parse.urlencode({
            "action": "query",
            "titles": title,
            "prop": "pageimages",
            "format": "json",
            "pithumbsize": 960,
            "redirects": 1
        })
        url = f"https://es.wikipedia.org/w/api.php?{params}"
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=8) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            pages = data.get("query", {}).get("pages", {})
            for page_id, page in pages.items():
                if page_id != "-1" and "thumbnail" in page:
                    return page["thumbnail"]["source"]
    except Exception as e:
        print(f"  [warn] No se pudo obtener imagen para '{title}': {e}")
    return None

RICH_STATES = [
    {
        "id": 1,
        "name": "Amazonas",
        "capital": "Puerto Ayacucho",
        "iso_code": "VE-X",
        "population": 187000,
        "surface": 177617,
        "region": "Región Guayana",
        "phone_prefix": "0248",
        "latitude": 5.6639,
        "longitude": -67.6236,
        "geographic_location": "Ubicado al extremo sur de Venezuela en la Región Guayana. Limita al norte con el estado Bolívar, al noroeste con Apure, al este y sur con Brasil y al oeste con Colombia (separado por los ríos Orinoco, Atabapo y Negro). Dominado por selva amazónica, tepuyes del Escudo Guayanés y grandes cuencas fluviales.",
        "climate": "Tropical lluvioso de selva y sabana, con temperaturas cálidas entre 24 °C y 32 °C durante todo el año y abundantes precipitaciones.",
        "economy": "Ecoturismo, agricultura de subsistencia (yuca, plátano, cacao), pesca fluvial, artesanía indígena y comercio fronterizo.",
        "description": "Amazonas es el segundo estado más extenso de Venezuela y el corazón de la biodiversidad del país. Hogar de más de 19 pueblos indígenas —como los yanomami, piaroa, yekuana y baniva—, su territorio combina selvas vírgenes, monumentales tepuyes como el Cerro Autana y el Cerro Duida, y el nacimiento del río Orinoco. Su capital, Puerto Ayacucho, es la puerta de entrada a una de las regiones naturales más impresionantes del planeta.",
        "attractions": [
            {
                "name": "Cerro Autana",
                "wiki": "Cerro Autana",
                "category": "Monumento Natural",
                "location": "Municipio Autana",
                "description": "Tepuy sagrado para la etnia piaroa, conocido como el 'Árbol de la Vida'. Se eleva más de 1.200 metros sobre la selva y posee cuevas de cuarcita únicas en el mundo."
            },
            {
                "name": "Tobogán de la Selva",
                "wiki": "Tobogán de la Selva",
                "category": "Balneario Natural",
                "location": "Cerca de Puerto Ayacucho",
                "description": "Laja de piedra natural por donde descienden las aguas cristalinas del río Coromoto, formando un tobogán natural rodeado de selva tropical."
            },
            {
                "name": "Piedra de la Tortuga",
                "wiki": "Piedra de la Tortuga",
                "category": "Monumento Natural",
                "location": "Municipio Atures",
                "description": "Impresionante formación granítica con forma de tortuga que alberga petroglifos y pinturas rupestres indígenas milenarias."
            },
            {
                "name": "Parque Nacional Parima Tapirapecó",
                "wiki": "Parque nacional Parima-Tapirapecó",
                "category": "Parque Nacional",
                "location": "Sur del estado Amazonas",
                "description": "El parque nacional más grande de Venezuela, donde nace el río Orinoco y habitan comunidades yanomami en selva virgen."
            }
        ],
        "dishes": [
            {
                "name": "Pescado a la brasa (Pavana o Morocoto)",
                "description": "Pescados de río frescos asados a la leña, servidos tradicionalmente con casabe y ajicero picante.",
                "ingredients": "Morocoto o pavón, sal, limón, casabe, ají dulce y picante"
            },
            {
                "name": "Mañoco y Casabe",
                "description": "Derivados tradicionales de la yuca amarga procesada en sebucán; el mañoco es harina granulada tostada y el casabe es una torta crujiente.",
                "ingredients": "Yuca amarga rallada, prensada y tostada en budare"
            },
            {
                "name": "Catara",
                "description": "Salsa picante tradicional elaborada con el jugo cocido de la yuca amarga (yare), ajíes amazónicos y hormigas bachaco.",
                "ingredients": "Yare de yuca, ají picante amazónico, especias, bachacos"
            }
        ],
        "traditions": [
            {
                "name": "Warime (Fiesta Piaroa)",
                "date_or_season": "Época de cosecha",
                "description": "Ceremonia sagrada del pueblo piaroa con máscaras tejidas, danzas y cantos rituales para celebrar la abundancia y la armonía con la selva."
            },
            {
                "name": "Feria Internacional de la Selva y el Orinoco",
                "date_or_season": "Diciembre",
                "description": "Encuentro cultural y artesanal en Puerto Ayacucho que reúne muestras indígenas, gastronomía amazónica y música tradicional."
            }
        ]
    },
    {
        "id": 2,
        "name": "Anzoátegui",
        "capital": "Barcelona",
        "iso_code": "VE-B",
        "population": 1890000,
        "surface": 43300,
        "region": "Región Nor-Oriental",
        "phone_prefix": "0281",
        "latitude": 10.1362,
        "longitude": -64.6862,
        "geographic_location": "Ubicado en el noreste de Venezuela. Limita al norte con el mar Caribe, al noreste con Sucre, al este con Monagas, al sur con el río Orinoco (que lo separa de Bolívar), al oeste con Guárico y al noroeste con Miranda. Combina playas caribeñas, islas y extensas mesas llaneras.",
        "climate": "Tropical cálido y semiárido en la costa (27 °C a 33 °C), con sabana cálida hacia la Mesa de Guanipa en el sur.",
        "economy": "Industria petrolera y petroquímica (Complejo José Antonio Anzoátegui, Faja Petrolífera del Orinoco), turismo costero, pesca y agricultura.",
        "description": "Anzoátegui es un vibrante estado nororiental famoso por sus playas de aguas cristalinas, sus islas en el Parque Nacional Mochima y su dinamismo energético y comercial. Su capital, Barcelona, conserva un valioso casco histórico colonial, mientras que Puerto La Cruz y Lechería forman uno de los ejes turísticos y náuticos más modernos del Caribe venezolano.",
        "attractions": [
            {
                "name": "Parque Nacional Mochima",
                "wiki": "Parque nacional Mochima",
                "category": "Parque Nacional",
                "location": "Costa norte entre Puerto La Cruz y Cumaná",
                "description": "Conjunto de islas, bahías y arrecifes coralinos ideales para paseos en lancha, buceo y disfrute de playas como Playa El Faro y Las Chimanas."
            },
            {
                "name": "Casco Histórico de Barcelona",
                "wiki": "Barcelona (Venezuela)",
                "category": "Patrimonio Histórico",
                "location": "Barcelona",
                "description": "Alberga la Catedral de San Cristóbal, la Casa Fuerte (monumento de la independencia) y el Museo de Anzoátegui."
            },
            {
                "name": "Cerro El Morro y Playas de Lechería",
                "wiki": "Lechería",
                "category": "Turístico / Costero",
                "location": "Municipio Diego Bautista Urbaneja",
                "description": "Mirador costero con vistas panorámicas a la bahía, rodeado de playas urbanas, canales navegables y el Fortín de la Magdalena."
            }
        ],
        "dishes": [
            {
                "name": "Pastel de Chucho o Raya",
                "description": "Clásico plato oriental en capas de pescado guisado, plátano maduro frito y queso gratinado.",
                "ingredients": "Pescado (chucho o raya), plátano maduro, ají dulce, cebolla, papelón, queso"
            },
            {
                "name": "Empanadas de Cazón",
                "description": "Crujientes empanadas de harina de maíz rellenas de cazón guisado con ají dulce y onoto, infaltables en las playas orientales.",
                "ingredients": "Harina de maíz precocida, cazón desmechado, ají dulce, ajo, cebolla, onoto"
            },
            {
                "name": "Hervido de Pescado Oriental",
                "description": "Sopa sustanciosa de pescado fresco del Caribe con verduras locales y un toque de limón y ají.",
                "ingredients": "Pescado de mar, ocumo, auyama, yuca, plátano verde, cilantro, ají dulce"
            }
        ],
        "traditions": [
            {
                "name": "Festividades de la Virgen de la Candelaria",
                "date_or_season": "2 de febrero",
                "description": "Celebración patronal en Cantaura con misas, procesiones, música oriental y ferias populares."
            },
            {
                "name": "El Pájaro Guarandol y Diversiones Orientales",
                "date_or_season": "Diciembre y Carnaval",
                "description": "Comparsas teatrales y musicales tradicionales que recorren las calles con cantos, bailes y coloridos trajes."
            }
        ]
    },
    {
        "id": 3,
        "name": "Apure",
        "capital": "San Fernando de Apure",
        "iso_code": "VE-C",
        "population": 680000,
        "surface": 76500,
        "region": "Región de los Llanos",
        "phone_prefix": "0247",
        "latitude": 7.8878,
        "longitude": -67.4724,
        "geographic_location": "Ubicado al suroeste de Venezuela en los Llanos Bajos. Limita al norte con Táchira, Barinas y Guárico, al este con Bolívar, al sureste con Amazonas y al sur y oeste con Colombia. Su territorio es una inmensa planicie surcada por los ríos Apure, Arauca, Capanaparo y Meta.",
        "climate": "Tropical de sabana con dos estaciones bien marcadas: sequía (noviembre-abril) y lluvias intensas (mayo-octubre) que inundan amplios esteros.",
        "economy": "Ganadería bovina y bufalina (principal productor del país), producción de queso llanero, agricultura y ecoturismo de hatos.",
        "description": "Apure es la esencia pura del llano venezolano, tierra de horizontes infinitos, hatos ganaderos, ríos caudalosos y faenas de arreo. Escenario que inspiró la célebre novela 'Doña Bárbara' de Rómulo Gallegos, ofrece espectáculos únicos de fauna silvestre como chigüires, babas, toninas y miles de aves acuáticas.",
        "attractions": [
            {
                "name": "Parque Nacional Santos Luzardo (Cinaruco-Capanaparo)",
                "wiki": "Parque nacional Santos Luzardo",
                "category": "Parque Nacional",
                "location": "Municipios Achaguas y Pedro Camejo",
                "description": "Extensas sabanas, ríos de aguas claras, galeras rocosas y los sorprendentes Médanos de la Soledad en pleno llano."
            },
            {
                "name": "Hato El Cedral",
                "wiki": "Hato El Cedral",
                "category": "Ecoturismo",
                "location": "Municipio Muñoz",
                "description": "Famoso refugio de vida silvestre donde se observan caimanes del Orinoco, anacondas, chigüires, osos hormigueros y garzas en libertad."
            },
            {
                "name": "Puente María Nieves y Paseo Libertador",
                "wiki": "San Fernando de Apure",
                "category": "Urbano / Cultural",
                "location": "San Fernando de Apure",
                "description": "Icónico puente sobre el río Apure que conecta el estado con Guárico y centro de la vida cultural sanfernandina."
            }
        ],
        "dishes": [
            {
                "name": "Carne en Vara",
                "description": "Cortes de res ensartados en varas de madera y asados lentamente a las brasas de leña, servidos con yuca sancochada y guasacaca.",
                "ingredients": "Carne de res, sal gruesa, yuca, limón, guasacaca"
            },
            {
                "name": "Pisillo de Chigüire o Baba",
                "description": "Carne seca y desmechada guisada con aliños criollos, plato emblemático de la Semana Santa llanera.",
                "ingredients": "Carne seca desmechada, cebolla, ajo, ají dulce, pimentón, onoto"
            },
            {
                "name": "Queso Llanero y Cachapa",
                "description": "Cachapas de maíz tierno servidas con abundante queso de mano o queso llanero salado recién cuajado.",
                "ingredients": "Maíz tierno, leche, sal, queso llanero fresco, mantequilla"
            }
        ],
        "traditions": [
            {
                "name": "Fiestas de Elorza",
                "date_or_season": "19 de marzo",
                "description": "La mayor celebración de la música llanera en Venezuela, con toros coleados, joropo, contrapunteo y desfiles en honor a San José."
            },
            {
                "name": "El Joropo Llanero y los Toros Coleados",
                "date_or_season": "Todo el año",
                "description": "Expresión musical con arpa, cuatro y maracas acompañada de baile zapateado y competencias tradicionales en mangas de coleo."
            }
        ]
    },
    {
        "id": 4,
        "name": "Aragua",
        "capital": "Maracay",
        "iso_code": "VE-D",
        "population": 2068000,
        "surface": 7014,
        "region": "Región Central",
        "phone_prefix": "0243",
        "latitude": 10.2469,
        "longitude": -67.5958,
        "geographic_location": "Ubicado en el centro-norte de Venezuela. Limita al norte con el mar Caribe, al este con La Guaira y Miranda, al sur con Guárico y al oeste con Carabobo. Abarca costas caribeñas, la Cordillera de la Costa, el fértil valle de Aragua y parte del Lago de Valencia.",
        "climate": "Variado según la altitud: cálido en los valles y costas (25 °C a 31 °C) y fresco de montaña en la Colonia Tovar (14 °C a 20 °C).",
        "economy": "Industria manufacturera, agroindustria, cacao de fama mundial (Chuao), ganadería, comercio y turismo de playa y montaña.",
        "description": "Aragua es uno de los estados más diversos de Venezuela pese a su tamaño compacto: en menos de dos horas se pasa de las montañas nubladas de la Colonia Tovar —un pintoresco pueblo de raíces alemanas— a las playas paradisíacas de Choroní, Cata y Chuao, cuna del mejor cacao del mundo. Su capital, Maracay, es conocida como la 'Ciudad Jardín'.",
        "attractions": [
            {
                "name": "Colonia Tovar",
                "wiki": "Colonia Tovar",
                "category": "Pueblo Turístico",
                "location": "Municipio Tovar",
                "description": "Encantador pueblo de montaña fundado en 1843 por inmigrantes alemanes, famoso por su arquitectura alpina, fresas con crema y clima frío."
            },
            {
                "name": "Parque Nacional Henri Pittier",
                "wiki": "Parque nacional Henri Pittier",
                "category": "Parque Nacional",
                "location": "Cordillera de la Costa",
                "description": "El parque nacional más antiguo de Venezuela (1937), santuario de selva nublada y observación de aves que desciende hasta el mar Caribe."
            },
            {
                "name": "Choroní y Puerto Colombia",
                "wiki": "Choroní",
                "category": "Playa / Pueblo Colonial",
                "location": "Municipio Girardot",
                "description": "Pueblo colonial costero rodeado de cocoteros, playas de aguas turquesas como Playa Grande y ritmo de tambores afrovenezolanos."
            },
            {
                "name": "Bahía de Cata y Chuao",
                "wiki": "Chuao",
                "category": "Playa / Patrimonio Agrícola",
                "location": "Municipio Ocumare de la Costa de Oro",
                "description": "Hermosas bahías caribeñas y el legendario valle de Chuao, reconocido mundialmente por su cacao criollo de denominación de origen."
            }
        ],
        "dishes": [
            {
                "name": "Albóndigas y Salchichas Alemanas con Chucrut",
                "description": "Herencia gastronómica de la Colonia Tovar, servidas con puré de papas, mostaza artesanal y cerveza local.",
                "ingredients": "Salchichas artesanales, repollo fermentado, papas, especias"
            },
            {
                "name": "Pescado Frito con Tostones en Choroní",
                "description": "Pargo o catalana recién pescados, fritos hasta quedar crujientes y acompañados de tostones, ensalada rallada y arepitas.",
                "ingredients": "Pescado fresco, plátano verde, repollo, zanahoria, limón"
            },
            {
                "name": "Fresas con Crema y Chocolate de Chuao",
                "description": "Postres icónicos del estado: fresas frescas de montaña con crema batida y bombones artesanales de cacao de Chuao.",
                "ingredients": "Fresas frescas, crema de leche, azúcar, cacao criollo de Chuao"
            }
        ],
        "traditions": [
            {
                "name": "Diablos Danzantes de Chuao y Cata",
                "date_or_season": "Corpus Christi (mayo/junio)",
                "description": "Manifestación declarada Patrimonio Cultural Inmaterial de la Humanidad por la UNESCO, con máscaras artesanales y danzas rituales."
            },
            {
                "name": "Tambores de San Juan Bautista",
                "date_or_season": "23 y 24 de junio",
                "description": "Vibrante celebración afrovenezolana en Choroní, Ocumare y Cata al ritmo de tambores cumaco y cantos de sirena."
            }
        ]
    },
    {
        "id": 5,
        "name": "Barinas",
        "capital": "Barinas",
        "iso_code": "VE-E",
        "population": 1016000,
        "surface": 35200,
        "region": "Región de los Andes",
        "phone_prefix": "0273",
        "latitude": 8.6226,
        "longitude": -70.2075,
        "geographic_location": "Ubicado en el suroccidente del país, entre el piedemonte andino y los Llanos Occidentales. Limita al norte con Trujillo, Portuguesa y Cojedes, al este con Guárico, al sur con Apure y al oeste con Mérida y Táchira.",
        "climate": "Tropical cálido de sabana en los llanos (26 °C a 32 °C) y templado fresco en las zonas altas del piedemonte andino como Altamira de Cáceres y Calderas.",
        "economy": "Ganadería bovina, agricultura (maíz, arroz, plátano, café, cacao), explotación petrolera (Cuenca Barinas-Apure) y turismo de aventura.",
        "description": "Barinas es la puerta de encuentro entre los Andes y el Llano. Conocida por sus ríos bravos ideales para el rafting, sus fértiles sabanas ganaderas y sus pueblos cafeteros de montaña como Calderas y Altamira de Cáceres, combina hospitalidad llanera, historia colonial y naturaleza exuberante.",
        "attractions": [
            {
                "name": "Río Acequias y Rafting en Barinas",
                "wiki": "Barinas (estado)",
                "category": "Turismo de Aventura",
                "location": "Piedemonte Andino",
                "description": "Uno de los mejores destinos de Venezuela para practicar rafting y kayak en aguas rápidas rodeadas de selva de galería."
            },
            {
                "name": "Altamira de Cáceres y Calderas",
                "wiki": "Altamira de Cáceres",
                "category": "Pueblo Histórico / Montaña",
                "location": "Municipio Bolívar",
                "description": "Pintorescos pueblos andinos de clima fresco, cafetales, cascadas y arquitectura tradicional."
            },
            {
                "name": "Jardín Botánico de la UNELLEZ",
                "wiki": "Barinas (ciudad)",
                "category": "Parque / Naturaleza",
                "location": "Barinas",
                "description": "Pulmón vegetal de la capital con senderos, lagunas y colecciones de flora llanera y andina."
            }
        ],
        "dishes": [
            {
                "name": "Ternera a la Llanera",
                "description": "Carne tierna de becerro asada lentamente al carbón, acompañada de yuca, guasacaca y picante criollo.",
                "ingredients": "Carne de ternera, sal, ajo, yuca, aguacate"
            },
            {
                "name": "Sancocho de Bagre o Curito",
                "description": "Sopa tradicional de pescado de río muy apreciada en las zonas ribereñas de Barinas.",
                "ingredients": "Bagre o curito, plátano verde, yuca, ocumo, cilantro, ají dulce"
            },
            {
                "name": "Dulce de Lechosa y Majarete",
                "description": "Postres caseros típicos de las mesas barinesas, especialmente en festividades.",
                "ingredients": "Lechosa verde, papelón, clavos de olor, coco, harina de maíz"
            }
        ],
        "traditions": [
            {
                "name": "Ferias de Nuestra Señora del Pilar",
                "date_or_season": "Octubre",
                "description": "Fiestas patronales de la ciudad de Barinas con exposiciones ganaderas, toros coleados y festivales de música llanera."
            },
            {
                "name": "Paradura del Niño en el Piedemonte",
                "date_or_season": "Enero",
                "description": "Tradición andina celebrada en Barinitas, Altamira y Calderas con cantos, rosarios y procesiones navideñas."
            }
        ]
    },
    {
        "id": 6,
        "name": "Bolívar",
        "capital": "Ciudad Bolívar",
        "iso_code": "VE-F",
        "population": 1850000,
        "surface": 240528,
        "region": "Región Guayana",
        "phone_prefix": "0285",
        "latitude": 8.1292,
        "longitude": -63.5409,
        "geographic_location": "El estado más extenso de Venezuela, ubicado al sureste sobre el Escudo Guayanés. Limita al norte con el río Orinoco (Guárico, Anzoátegui, Monagas y Delta Amacuro), al este con la Guayana Esequiba, al sur con Brasil y al oeste con Amazonas y Apure.",
        "climate": "Tropical cálido de sabana y selva, más fresco en las tierras altas de la Gran Sabana (18 °C a 24 °C) y muy cálido en Ciudad Bolívar y Ciudad Guayana (28 °C a 35 °C).",
        "economy": "Minería (hierro, bauxita, oro, diamante), industrias básicas (acero y aluminio en Ciudad Guayana), generación hidroeléctrica (Represa de Guri) y turismo mundial.",
        "description": "Bolívar es una tierra monumental que alberga algunas de las formaciones geológicas más antiguas de la Tierra. En su territorio se encuentran el Parque Nacional Canaima, el Salto Ángel —la caída de agua más alta del mundo—, el Monte Roraima y la imponente confluencia de los ríos Orinoco y Caroní, junto al legado histórico de Ciudad Bolívar (antigua Angostura).",
        "attractions": [
            {
                "name": "Salto Ángel (Kerepakupai Vená)",
                "wiki": "Salto Ángel",
                "category": "Patrimonio de la Humanidad",
                "location": "Parque Nacional Canaima",
                "description": "La cascada ininterrumpida más alta del mundo (979 metros), que se precipita desde la cima del Auyantepuy."
            },
            {
                "name": "La Gran Sabana y Monte Roraima",
                "wiki": "Monte Roraima",
                "category": "Parque Nacional",
                "location": "Municipio Gran Sabana",
                "description": "Altiplanicie de sabanas, ríos de aguas color té, cascadas de jaspe y el legendario tepuy Roraima en la triple frontera con Brasil y Guyana."
            },
            {
                "name": "Parque La Llovizna y Cachamay",
                "wiki": "Parque La Llovizna",
                "category": "Parque Natural",
                "location": "Ciudad Guayana",
                "description": "Espectaculares saltos y rápidos del río Caroní rodeados de senderos, puentes y fauna silvestre en medio de la ciudad."
            },
            {
                "name": "Casco Histórico de Ciudad Bolívar y Puente Angostura",
                "wiki": "Ciudad Bolívar",
                "category": "Patrimonio Histórico",
                "location": "Ciudad Bolívar",
                "description": "Cuna del Congreso de Angostura de 1819, con casas coloniales coloridas, el Museo de Arte Moderno Jesús Soto y vistas al majestuoso Orinoco."
            }
        ],
        "dishes": [
            {
                "name": "Sapoara Frita o Rellena",
                "description": "Pescado emblemático del río Orinoco que solo se captura en agosto; cuenta la leyenda que quien come su cabeza se queda a vivir en Ciudad Bolívar.",
                "ingredients": "Sapoara fresca, sal, limón, ajo, ensalada y casabe"
            },
            {
                "name": "Palo a Pique Guayanés",
                "description": "Guiso tradicional de frijoles con arroz, carne de res o cerdo, papelón y especias.",
                "ingredients": "Frijol bayo, arroz, carne de res o cochino, papelón, ají dulce, cebolla"
            },
            {
                "name": "Pelao Guayanés",
                "description": "Arroz meloso cocido con gallina o pollo, papelón, aceitunas, alcaparras y aliños criollos.",
                "ingredients": "Gallina o pollo, arroz, papelón, alcaparras, aceitunas, onoto"
            }
        ],
        "traditions": [
            {
                "name": "Carnavales de El Callao",
                "date_or_season": "Febrero / Marzo",
                "description": "Patrimonio Cultural Inmaterial de la Humanidad (UNESCO), famosos por el calipso, las madamas con trajes coloridos, los mediopintos y diablos."
            },
            {
                "name": "Feria del Orinoco",
                "date_or_season": "Agosto",
                "description": "Celebración en Ciudad Bolívar coincidiendo con la crecida del río y la pesca de la sapoara."
            }
        ]
    },
    {
        "id": 7,
        "name": "Carabobo",
        "capital": "Valencia",
        "iso_code": "VE-G",
        "population": 2500000,
        "surface": 4650,
        "region": "Región Central",
        "phone_prefix": "0241",
        "latitude": 10.1620,
        "longitude": -68.0077,
        "geographic_location": "Ubicado en el centro-norte de Venezuela. Limita al norte con el mar Caribe (Golfo Triste), al este con Aragua, al sur con Guárico y Cojedes, y al oeste con Yaracuy. Incluye costas caribeñas, la Cordillera de la Costa y la ribera occidental del Lago de Valencia.",
        "climate": "Tropical cálido en los valles y costas (25 °C a 32 °C) y más fresco en los valles altos occidentales (Bejuma, Montalbán y Miranda).",
        "economy": "Principal centro industrial y manufacturero de Venezuela, actividad portuaria en Puerto Cabello, agricultura (cítricos, café) y comercio.",
        "description": "Carabobo es el motor industrial del país y escenario de la histórica Batalla de Carabobo (1821) que selló la independencia de Venezuela. Combina la pujanza urbana de Valencia, el patrimonio histórico y playas de Puerto Cabello —con su imponente Fortín Solano— y los apacibles valles altos de Bejuma y Montalbán.",
        "attractions": [
            {
                "name": "Campo de Carabobo",
                "wiki": "Campo de Carabobo",
                "category": "Monumento Histórico",
                "location": "Municipio Libertador",
                "description": "Majestuoso complejo monumental con el Arco del Triunfo que conmemora la batalla decisiva de la independencia venezolana el 24 de junio de 1821."
            },
            {
                "name": "Fortín Solano y Casco Histórico de Puerto Cabello",
                "wiki": "Fortín Solano",
                "category": "Patrimonio Histórico",
                "location": "Puerto Cabello",
                "description": "Fortaleza militar colonial del siglo XVIII con vistas panorámicas al Caribe, junto a la encantadora Calle Los Lanceros y el Castillo San Felipe."
            },
            {
                "name": "Isla Larga (Parque Nacional San Esteban)",
                "wiki": "Isla Larga",
                "category": "Playa / Parque Nacional",
                "location": "Frente a Puerto Cabello",
                "description": "Isla de arenas blancas y aguas cristalinas famosa por sus arrecifes coralinos y barcos hundidos ideales para el snorkeling."
            }
        ],
        "dishes": [
            {
                "name": "Panelas de San Joaquín",
                "description": "Bizcochos dulces y crujientes horneados dos veces, orgullo gastronómico del municipio San Joaquín desde el siglo XIX.",
                "ingredients": "Harina de trigo, huevos, azúcar, vainilla"
            },
            {
                "name": "Chicha de Maíz y Sancocho de Pargo",
                "description": "Platos tradicionales presentes tanto en los valles valencianos como en la costa de Puerto Cabello.",
                "ingredients": "Pargo fresco, verduras criollas, cilantro, maíz pilado"
            },
            {
                "name": "Torta de Naranja de los Valles Altos",
                "description": "Postre aromático elaborado con las famosas naranjas cultivadas en Bejuma, Montalbán y Miranda.",
                "ingredients": "Naranjas frescas, harina, huevos, azúcar, mantequilla"
            }
        ],
        "traditions": [
            {
                "name": "Baile de la Hamaca",
                "date_or_season": "Martes de Carnaval",
                "description": "Tradición popular de Puerto Cabello que mezcla teatro callejero, música de tambores y sátira festiva."
            },
            {
                "name": "Festividades de Nuestra Señora del Socorro",
                "date_or_season": "13 de noviembre",
                "description": "Celebración patronal de Valencia con misas solemnes en la Catedral y procesiones multitudinarias."
            }
        ]
    },
    {
        "id": 8,
        "name": "Cojedes",
        "capital": "San Carlos",
        "iso_code": "VE-H",
        "population": 401000,
        "surface": 14800,
        "region": "Región Central",
        "phone_prefix": "0258",
        "latitude": 9.6612,
        "longitude": -68.5827,
        "geographic_location": "Ubicado en el centro-occidente de Venezuela, transición entre la Cordillera de la Costa y los Llanos Centrales. Limita al norte con Yaracuy y Carabobo, al este con Guárico, al sur con Barinas y al oeste con Portuguesa y Lara.",
        "climate": "Tropical cálido de sabana con temperaturas medias entre 26 °C y 32 °C y marcada estación de lluvias entre mayo y octubre.",
        "economy": "Agricultura (arroz, maíz, sorgo, ñame, mango), ganadería bovina y porcina, silvicultura y agroindustria.",
        "description": "Cojedes es una tierra acogedora de llanuras fértiles, colinas suaves y tradición agrícola, conocida como la 'Tierra del Mango'. Su capital, San Carlos, destaca por su arquitectura histórica colonial, mientras que el Parque Nacional Tirgua resguarda importantes cuencas y bosques montanos al norte del estado.",
        "attractions": [
            {
                "name": "Parque Nacional General Manuel Manrique (Tirgua)",
                "wiki": "Parque nacional Tirgua",
                "category": "Parque Nacional",
                "location": "Norte de Cojedes",
                "description": "Área protegida de montañas, ríos cristalinos y bosques nublados ideal para el senderismo y el avistamiento de fauna."
            },
            {
                "name": "Iglesia de San Juan Bautista y Casa La Blanquera",
                "wiki": "San Carlos (Venezuela)",
                "category": "Patrimonio Histórico",
                "location": "San Carlos",
                "description": "Joyas de la arquitectura colonial del siglo XVIII en el corazón de la capital cojedeña."
            },
            {
                "name": "Hato Piñero",
                "wiki": "Hato Piñero",
                "category": "Ecoturismo",
                "location": "Municipio Girardot",
                "description": "Reconocida reserva privada de fauna silvestre y observación de aves en los llanos de Cojedes."
            }
        ],
        "dishes": [
            {
                "name": "Pabellón Llanero y Carne Asada",
                "description": "Versión llanera con carne guisada o pisillo, arroz, caraotas y tajadas, acompañada de queso fresco.",
                "ingredients": "Carne de res, caraotas negras, arroz, plátano maduro, queso"
            },
            {
                "name": "Majarete y Jalea de Mango",
                "description": "Dulces criollos muy populares gracias a la abundante producción de mangos en el estado.",
                "ingredients": "Mango verde, azúcar, maíz, leche de coco, canela"
            },
            {
                "name": "Pastel de Morrocoy o Pescado de Río",
                "description": "Preparaciones tradicionales de las zonas rurales y riberas del río Cojedes.",
                "ingredients": "Pescado de río, papa, huevo, aliños criollos, onoto"
            }
        ],
        "traditions": [
            {
                "name": "Diablos Danzantes de Tinaquillo",
                "date_or_season": "Corpus Christi",
                "description": "Cofradía tradicional que rinde culto al Santísimo Sacramento con danzas y máscaras artesanales."
            },
            {
                "name": "Feria del Mango de San Carlos",
                "date_or_season": "Mayo",
                "description": "Festividad agrícola y cultural que celebra la cosecha del mango con gastronomía, artesanía y música llanera."
            }
        ]
    },
    {
        "id": 9,
        "name": "Delta Amacuro",
        "capital": "Tucupita",
        "iso_code": "VE-Y",
        "population": 200000,
        "surface": 40200,
        "region": "Región Guayana",
        "phone_prefix": "0287",
        "latitude": 9.0581,
        "longitude": -62.0500,
        "geographic_location": "Ubicado en el extremo oriental de Venezuela, donde el río Orinoco se abre en un gigantesco abanico de caños hacia el océano Atlántico. Limita al norte con el Golfo de Paria y el Atlántico, al este con el Atlántico y Guyana, al sur con Bolívar y al oeste con Monagas.",
        "climate": "Tropical lluvioso y húmedo todo el año, con temperaturas promedio de 26 °C a 30 °C.",
        "economy": "Pesca fluvial y marítima, agricultura (cacao, plátano, palma africana), ganadería bufalina, artesanía warao y ecoturismo.",
        "description": "Delta Amacuro es un laberinto fascinante de ríos, islas fluviales y selvas de manglar donde el majestuoso Orinoco desemboca en el océano Atlántico. Es el hogar ancestral del pueblo indígena warao —maestros navegantes y tejedores de fibra de moriche— y un paraíso para el ecoturismo de selva y agua.",
        "attractions": [
            {
                "name": "Parque Nacional Mariusa (Delta del Orinoco)",
                "wiki": "Parque nacional Mariusa",
                "category": "Parque Nacional",
                "location": "Delta del Orinoco",
                "description": "Ecosistema único de caños, selvas inundables, delfines de río, monos araguatos y comunidades warao sobre palafitos."
            },
            {
                "name": "Catedral de la Divina Pastora",
                "wiki": "Tucupita",
                "category": "Patrimonio Arquitectónico",
                "location": "Tucupita",
                "description": "Imponente templo de estilo neoclásico y principal símbolo arquitectónico de la capital deltana."
            },
            {
                "name": "Caño Manamo y Paseo Malecón Manamo",
                "wiki": "Caño Manamo",
                "category": "Natural / Urbano",
                "location": "Tucupita",
                "description": "Bulevar ribereño ideal para contemplar atardeceres sobre el caño y embarcar hacia excursiones por el delta."
            }
        ],
        "dishes": [
            {
                "name": "Busco o Curito en Coco",
                "description": "Pescado de río cocinado en cremosa salsa de leche de coco con ají dulce y especias.",
                "ingredients": "Pescado busco o curito, leche de coco, ají dulce, cebolla, cilantro"
            },
            {
                "name": "Tarkari de Chivo o Pollo",
                "description": "Guiso aromático al curry heredado de la influencia antillana y trinitaria en el oriente venezolano.",
                "ingredients": "Pollo o chivo, curry, ajo, cebolla, pimentón, aceite"
            },
            {
                "name": "Moriche y Yuruma",
                "description": "Alimentos tradicionales del pueblo warao obtenidos de la palma de moriche, el 'árbol de la vida' del delta.",
                "ingredients": "Fruto y fécula de palma de moriche"
            }
        ],
        "traditions": [
            {
                "name": "Artesanía Warao en Fibra de Moriche",
                "date_or_season": "Todo el año",
                "description": "Cestería, chinchorros y collares tejidos a mano con fibras naturales teñidas con tintes vegetales."
            },
            {
                "name": "Fiestas de la Divina Pastora de Tucupita",
                "date_or_season": "Mayo",
                "description": "Celebraciones religiosas y culturales con música oriental, danzas y regatas en el caño Manamo."
            }
        ]
    },
    {
        "id": 10,
        "name": "Falcón",
        "capital": "Coro",
        "iso_code": "VE-I",
        "population": 1090000,
        "surface": 24800,
        "region": "Región Centro-Occidental",
        "phone_prefix": "0268",
        "latitude": 11.4045,
        "longitude": -69.6734,
        "geographic_location": "Ubicado en el noroeste de Venezuela, frente a las islas de Aruba y Curazao. Limita al norte con el mar Caribe y el Golfo de Venezuela, al este con el Caribe, al sur con Yaracuy y Lara, y al oeste con Zulia. Incluye la Península de Paraguaná y la Sierra de San Luis.",
        "climate": "Semiárido y cálido en la costa y Paraguaná (28 °C a 34 °C), y fresco húmedo en la Sierra de Falcón.",
        "economy": "Refinación petrolera (Centro de Refinación Paraguaná), turismo de playas y dunas, zona libre comercial, ganadería caprina y pesca.",
        "description": "Falcón es un mosaico de contrastes geográficos únicos en Sudamérica: dunas desérticas en los Médanos de Coro, cayos paradisíacos en el Parque Nacional Morrocoy, sierras verdes con cuevas y cascadas, y el centro histórico de Santa Ana de Coro, declarado Patrimonio Cultural de la Humanidad por la UNESCO.",
        "attractions": [
            {
                "name": "Parque Nacional Médanos de Coro",
                "wiki": "Parque nacional Los Médanos de Coro",
                "category": "Parque Nacional",
                "location": "Coro / Istmo de Paraguaná",
                "description": "Impresionantes dunas de arena dorada moldeadas constantemente por los vientos alisios, únicas en el Caribe venezolano."
            },
            {
                "name": "Parque Nacional Morrocoy",
                "wiki": "Parque nacional Morrocoy",
                "category": "Parque Nacional / Playas",
                "location": "Tucacas y Chichiriviche",
                "description": "Archipiélago de cayos de arena blanca y aguas turquesas como Cayo Sombrero, Cayo Sal y Cayo Muerto."
            },
            {
                "name": "Centro Histórico de Santa Ana de Coro",
                "wiki": "Coro (Venezuela)",
                "category": "Patrimonio de la Humanidad",
                "location": "Coro",
                "description": "Una de las ciudades más antiguas de Venezuela (1527), famosa por su arquitectura de barro colonial y colores vibrantes."
            },
            {
                "name": "Cabo San Román y Adícora",
                "wiki": "Cabo San Román",
                "category": "Costero / Deportes",
                "location": "Península de Paraguaná",
                "description": "Punto más septentrional de la Venezuela continental y playas de clase mundial para kitesurf y windsurf en Adícora."
            }
        ],
        "dishes": [
            {
                "name": "Chivo en Coco",
                "description": "Plato insignia falconiano: carne de chivo guisada lentamente en leche de coco con curry, ají dulce y especias.",
                "ingredients": "Carne de chivo, leche de coco, cebolla, ajo, ají dulce, curry, onoto"
            },
            {
                "name": "Arepa Pelada",
                "description": "Arepa artesanal elaborada con maíz pilado cocido con ceniza o cal, de textura suave y sabor inconfundible.",
                "ingredients": "Maíz blanco pelado, sal, agua"
            },
            {
                "name": "Dulce de Leche de Cabra y Cocuy Pecayero",
                "description": "Manjar tradicional de leche de cabra y el famoso destilado artesanal de agave con Denominación de Origen Controlada.",
                "ingredients": "Leche de cabra, azúcar, agave cocuy"
            }
        ],
        "traditions": [
            {
                "name": "Baile de las Turas",
                "date_or_season": "Septiembre",
                "description": "Danza ritual de origen indígena ayaman celebrada en la sierra para agradecer por las cosechas de maíz."
            },
            {
                "name": "Tambor Coriano y Locos de La Vela",
                "date_or_season": "28 de diciembre",
                "description": "Colorido desfile de comparsas y máscaras en La Vela de Coro por el Día de los Santos Inocentes."
            }
        ]
    },
    {
        "id": 11,
        "name": "Guárico",
        "capital": "San Juan de los Morros",
        "iso_code": "VE-J",
        "population": 950000,
        "surface": 64986,
        "region": "Región de los Llanos",
        "phone_prefix": "0246",
        "latitude": 9.9115,
        "longitude": -67.3538,
        "geographic_location": "Ubicado en el centro del país, corazón de los Llanos Centrales. Limita al norte con Carabobo, Aragua y Miranda, al este con Anzoátegui, al sur con Bolívar y Apure, y al oeste con Barinas y Cojedes.",
        "climate": "Tropical cálido de sabana (26 °C a 33 °C), con lluvias entre mayo y octubre.",
        "economy": "Granero de Venezuela: producción de cereales (arroz, maíz, sorgo), tomate, cebolla, ganadería bovina y quesos llaneros.",
        "description": "Guárico es el corazón geográfico y agrícola de Venezuela. Desde los imponentes Morros de San Juan al norte hasta las infinitas sabanas de Calabozo y el Parque Nacional Aguaro-Guariquito al sur, combina paisajes llaneros, aguas termales, embalses gigantescos y una profunda cultura de arpa, cuatro y maracas.",
        "attractions": [
            {
                "name": "Monumento Natural Arístides Rojas (Morros de San Juan)",
                "wiki": "Monumento natural Arístides Rojas",
                "category": "Monumento Natural",
                "location": "San Juan de los Morros",
                "description": "Formaciones de roca caliza arrecifal que se alzan abruptamente sobre la capital, icono del estado Guárico."
            },
            {
                "name": "Parque Nacional Aguaro-Guariquito",
                "wiki": "Parque nacional Aguaro-Guariquito",
                "category": "Parque Nacional",
                "location": "Sur de Guárico",
                "description": "Extensa reserva de sabanas, morichales, ríos cristalinos y fauna llanera ideal para el ecoturismo."
            },
            {
                "name": "Aguas Termales de San Juan de los Morros",
                "wiki": "San Juan de los Morros",
                "category": "Balneario Termal",
                "location": "San Juan de los Morros",
                "description": "Fuentes de aguas sulfurosas con propiedades terapéuticas conocidas desde el siglo XIX."
            }
        ],
        "dishes": [
            {
                "name": "Pisillo Guariqueño",
                "description": "Carne de res o pescado seco desmechado y sofrito con aliños criollos, servido con arepa o casabe.",
                "ingredients": "Carne seca, cebolla, ají dulce, ajo, pimentón, onoto"
            },
            {
                "name": "Mondongo Llanero",
                "description": "Sopa espesa y aromática de panza y patas de res con verduras y un toque de limón.",
                "ingredients": "Panza de res, yuca, ocumo, papa, auyama, repollo, cilantro"
            },
            {
                "name": "Queso de Mano y Cachapa",
                "description": "Uno de los quesos más suaves y famosos de Venezuela, elaborado artesanalmente en los hatos guariqueños.",
                "ingredients": "Leche fresca de vaca, cuajo, maíz tierno"
            }
        ],
        "traditions": [
            {
                "name": "Velorios de Cruz de Mayo",
                "date_or_season": "Mayo",
                "description": "Cantos de fulía, décimas y rezos alrededor de cruces adornadas con flores para pedir buenas lluvias."
            },
            {
                "name": "Ferias de la Candelaria de Valle de la Pascua",
                "date_or_season": "Febrero",
                "description": "Exposición agropecuaria, toros coleados y conciertos de música llanera."
            }
        ]
    },
    {
        "id": 12,
        "name": "Lara",
        "capital": "Barquisimeto",
        "iso_code": "VE-K",
        "population": 2050000,
        "surface": 19800,
        "region": "Región Centro-Occidental",
        "phone_prefix": "0251",
        "latitude": 10.0678,
        "longitude": -69.3474,
        "geographic_location": "Ubicado en el centro-occidente de Venezuela. Limita al norte con Falcón, al este con Yaracuy y Cojedes, al sur con Portuguesa y Trujillo, y al oeste con Zulia. Combina depresiones semiáridas, valles agrícolas y estribaciones andinas.",
        "climate": "Semiárido cálido en Barquisimeto y Carora (24 °C a 32 °C) y fresco de montaña en Sanare y Cubiro (16 °C a 22 °C).",
        "economy": "Agricultura (hortalizas en Quíbor, café en Sanare, caña de azúcar, piña), ganadería caprina y bovina (raza Carora), artesanía y comercio.",
        "description": "Lara es la capital musical y artesanal de Venezuela. Barquisimeto, la 'Ciudad de los Crepúsculos', deslumbra con sus atardeceres rojizos, su Catedral moderna y la procesión de la Divina Pastora, una de las más multitudinarias de América Latina. Sus pueblos como Tintorero, Quíbor, Carora y Sanare preservan la mejor artesanía y música del golpe tocuyano.",
        "attractions": [
            {
                "name": "Obelisco y Monumento Manto de María Divina Pastora",
                "wiki": "Manto de María Divina Pastora",
                "category": "Monumento",
                "location": "Barquisimeto",
                "description": "El monumento mariano más alto del mundo (62 metros) y el icónico Obelisco, símbolos modernos de la capital larense."
            },
            {
                "name": "Parque Nacional Yacambú y Sanare",
                "wiki": "Parque nacional Yacambú",
                "category": "Parque Nacional",
                "location": "Municipio Andrés Eloy Blanco",
                "description": "Bosques nublados, la fumarola volcánica de Sanare y pueblos cafeteros de clima fresco."
            },
            {
                "name": "Tintorero y Valle de Quíbor",
                "wiki": "Tintorero",
                "category": "Cultural / Artesanal",
                "location": "Municipio Jiménez",
                "description": "Cuna de maestros tejedores de hamacas y cerámica tradicional, junto a museos arqueológicos indígenas."
            },
            {
                "name": "Casco Colonial de Carora",
                "wiki": "Carora",
                "category": "Patrimonio Histórico",
                "location": "Municipio Torres",
                "description": "Uno de los conjuntos coloniales mejor conservados de Venezuela, con calles empedradas y casonas centenarias."
            }
        ],
        "dishes": [
            {
                "name": "Tostada Caroreña",
                "description": "Arepa frita rellena de carne mechada o caraotas, cubierta con queso rallado, tajadas, aguacate y salsa rosada.",
                "ingredients": "Arepa frita, carne mechada, caraotas, plátano maduro, queso, salsa"
            },
            {
                "name": "Mondongo de Chivo",
                "description": "Sopa tradicional larense preparada con vísceras y patas de chivo, verduras y especias locales.",
                "ingredients": "Chivo, papa, yuca, garbanzos, ají dulce, cilantro"
            },
            {
                "name": "Suero de Leche y Acemitas Tocuyanas",
                "description": "Panecillos dulces con papelón y anís acompañados del cremoso suero de leche larense.",
                "ingredients": "Harina de trigo, papelón, anís, leche fermentada con sal"
            }
        ],
        "traditions": [
            {
                "name": "Procesión de la Divina Pastora",
                "date_or_season": "14 de enero",
                "description": "Peregrinación mariana desde Santa Rosa hasta Barquisimeto que reúne a millones de fieles cada año."
            },
            {
                "name": "El Tamunangue (Sones de Negro)",
                "date_or_season": "13 de junio",
                "description": "Suite de siete bailes tradicionales con garrotes y música de cuatros en honor a San Antonio de Padua."
            }
        ]
    },
    {
        "id": 13,
        "name": "Mérida",
        "capital": "Mérida",
        "iso_code": "VE-L",
        "population": 1025000,
        "surface": 11300,
        "region": "Región de los Andes",
        "phone_prefix": "0274",
        "latitude": 8.5897,
        "longitude": -71.1561,
        "geographic_location": "Ubicado en el occidente de Venezuela en plena Cordillera de los Andes. Limita al norte con Zulia y Trujillo, al este con Barinas, al sur con Táchira y Barinas, y al oeste con Táchira y Zulia. Alberga las cumbres más altas del país, incluido el Pico Bolívar (4.978 m).",
        "climate": "De montaña y páramo: templado agradable en la ciudad de Mérida (18 °C a 24 °C) y muy frío con heladas y nevadas ocasionales en los páramos (0 °C a 10 °C).",
        "economy": "Turismo de montaña, agricultura de altura (papa, zanahoria, ajo, fresa, café, trucha), educación universitaria (ULA) y artesanía.",
        "description": "Mérida es el corazón andino de Venezuela, tierra de páramos cubiertos de frailejones, lagunas glaciares, pueblos pintorescos y el teleférico más alto y largo del mundo (Mukumbarí). Su capital es una vibrante ciudad universitaria llena de parques, plazas y hospitalidad serrana.",
        "attractions": [
            {
                "name": "Sistema Teleférico Mukumbarí",
                "wiki": "Teleférico de Mérida",
                "category": "Turístico / Montaña",
                "location": "Mérida - Pico Espejo",
                "description": "El teleférico más alto (4.765 m s. n. m.) y largo (12,5 km) del mundo, que asciende desde la ciudad hasta las nieves de la Sierra Nevada."
            },
            {
                "name": "Parque Nacional Sierra Nevada y Laguna de Mucubají",
                "wiki": "Laguna de Mucubají",
                "category": "Parque Nacional",
                "location": "Páramo de Mucubají",
                "description": "Paisajes de páramo andino, lagunas de origen glaciar, senderos hacia la Laguna Negra y vistas al Pico Bolívar."
            },
            {
                "name": "Pueblos del Páramo (Mucuchíes, San Rafael y Apartaderos)",
                "wiki": "Mucuchíes",
                "category": "Pueblos Turísticos",
                "location": "Eje del Páramo",
                "description": "Encantadores pueblos de arquitectura andina, capillas de piedra (como la de Juan Félix Sánchez) y criaderos de perros mucuchíes."
            }
        ],
        "dishes": [
            {
                "name": "Pisca Andina",
                "description": "Sopa reconfortante de desayuno hecha con caldo de pollo o agua, papas, cilantro, cebollín, leche, queso ahumado y huevo.",
                "ingredients": "Papas, cilantro, cebollín, leche, queso ahumado, huevo"
            },
            {
                "name": "Trucha a la Plancha o al Ajillo",
                "description": "Trucha fresca criada en las aguas heladas de los ríos andinos, servida con papas al vapor y ensalada.",
                "ingredients": "Trucha fresca, ajo, mantequilla, perejil, limón"
            },
            {
                "name": "Arepas de Trigo y Dulces Abrillantados",
                "description": "Arepas suaves de harina de trigo hechas en budare y los famosos dulces de leche moldeados en forma de frutas.",
                "ingredients": "Harina de trigo, leche, mantequilla, azúcar, colorantes naturales"
            }
        ],
        "traditions": [
            {
                "name": "Feria Internacional del Sol",
                "date_or_season": "Febrero / Marzo (Carnaval)",
                "description": "La gran fiesta de Mérida con desfiles, música, exposiciones culturales y elección de la Reina del Sol."
            },
            {
                "name": "La Paradura del Niño",
                "date_or_season": "Enero a 2 de febrero",
                "description": "Hermosa tradición navideña andina con cantos de violín, procesión del Niño Jesús, bizcochuelo y vino de mora."
            }
        ]
    },
    {
        "id": 14,
        "name": "Miranda",
        "capital": "Los Teques",
        "iso_code": "VE-M",
        "population": 3200000,
        "surface": 7950,
        "region": "Región Capital",
        "phone_prefix": "0212",
        "latitude": 10.3445,
        "longitude": -67.0433,
        "geographic_location": "Ubicado en el centro-norte de Venezuela. Limita al norte con La Guaira, Distrito Capital y el mar Caribe, al este con el Caribe y Anzoátegui, al sur con Guárico y al oeste con Aragua. Incluye los Altos Mirandinos, el este de Caracas, los Valles del Tuy, Guarenas-Guatire y la llanura costera de Barlovento.",
        "climate": "Muy variado: fresco de montaña en Los Teques y El Hatillo (16 °C a 22 °C) y cálido húmedo tropical en Barlovento y Higuerote (27 °C a 32 °C).",
        "economy": "Servicios financieros y comerciales (este de Caracas), industria manufacturera, cacao de Barlovento, flores y turismo.",
        "description": "Miranda es uno de los estados más poblados y contrastantes de Venezuela. Combina la vida cosmopolita del este de Caracas (Chacao, Baruta, El Hatillo) con el frescor montañoso de Los Teques, el legado afrovenezolano de los tambores y el cacao de Barlovento, y las playas caribeñas de Higuerote y Río Chico.",
        "attractions": [
            {
                "name": "Pueblo Colonial de El Hatillo",
                "wiki": "El Hatillo",
                "category": "Pueblo Turístico",
                "location": "Municipio El Hatillo",
                "description": "Encantador pueblo de casas coloniales coloridas, restaurantes gastronómicos, galerías de arte y ambiente bohemio."
            },
            {
                "name": "Parque Nacional Laguna de Tacarigua",
                "wiki": "Parque nacional Laguna de Tacarigua",
                "category": "Parque Nacional",
                "location": "Barlovento",
                "description": "Laguna costera de manglares, flamencos, corocoras y extensas playas vírgenes."
            },
            {
                "name": "Parque del Este (Generalísimo Francisco de Miranda)",
                "wiki": "Parque del Este (Caracas)",
                "category": "Parque Urbano",
                "location": "Municipio Sucre",
                "description": "Emblemático parque diseñado por Roberto Burle Marx con jardines, lagos, planetario y áreas deportivas."
            }
        ],
        "dishes": [
            {
                "name": "Cafunga Barloventeña",
                "description": "Postre afrovenezolano elaborado con cambur maduro, coco rallado, papelón y anís, envuelto y horneado en hoja de plátano.",
                "ingredients": "Cambur maduro, coco rallado, papelón, harina, anís, hoja de plátano"
            },
            {
                "name": "Sancocho de Pescado y Lebranche Asado",
                "description": "Especialidades costeras de Higuerote y Carenero servidas con tostones y ensalada.",
                "ingredients": "Lebranche o pargo, plátano verde, limón, cilantro"
            },
            {
                "name": "Cachapa con Queso de Mano de los Altos Mirandinos",
                "description": "Clásico paseo gastronómico en la carretera Panamericana y San Pedro de los Altos.",
                "ingredients": "Maíz tierno, queso de mano, cochino frito"
            }
        ],
        "traditions": [
            {
                "name": "Diablos Danzantes de Yare",
                "date_or_season": "Corpus Christi",
                "description": "La cofradía más famosa de los Diablos Danzantes de Venezuela (Patrimonio UNESCO), con más de 270 años de historia en San Francisco de Yare."
            },
            {
                "name": "Parranda de San Pedro de Guarenas y Guatire",
                "date_or_season": "29 de junio",
                "description": "Patrimonio Cultural Inmaterial de la Humanidad (UNESCO), con personajes como María Ignacia, coticeros y cantos de promesa."
            }
        ]
    },
    {
        "id": 15,
        "name": "Monagas",
        "capital": "Maturín",
        "iso_code": "VE-N",
        "population": 1020000,
        "surface": 28900,
        "region": "Región Nor-Oriental",
        "phone_prefix": "0291",
        "latitude": 9.7457,
        "longitude": -63.1832,
        "geographic_location": "Ubicado en el oriente de Venezuela. Limita al norte con Sucre, al este con Delta Amacuro y el Golfo de Paria, al sur con el río Orinoco (Bolívar) y al oeste con Anzoátegui. Combina montañas al norte (Macizo de Turimiquire) y extensas llanuras al centro y sur.",
        "climate": "Tropical cálido en las llanuras de Maturín (26 °C a 33 °C) y fresco de montaña en Caripe del Guácharo (16 °C a 22 °C).",
        "economy": "Industria petrolera y gasífera (El Furrial, Faja del Orinoco), agricultura (café, cacao, palma aceitera, naranja, yuca), ganadería y turismo.",
        "description": "Monagas combina la fuerza petrolera y agrícola de sus llanuras con la magia montañosa de Caripe, el 'Jardín de Oriente'. Su mayor tesoro natural es la Cueva del Guácharo, explorada por Alexander von Humboldt en 1799, mientras que Maturín es una de las ciudades más dinámicas del oriente venezolano.",
        "attractions": [
            {
                "name": "Parque Nacional El Guácharo (Cueva del Guácharo)",
                "wiki": "Cueva del Guácharo",
                "category": "Parque Nacional / Caverna",
                "location": "Caripe",
                "description": "Majestuosa caverna de piedra caliza con estalactitas y estalagmitas habitada por miles de guácharos, aves nocturnas únicas."
            },
            {
                "name": "Salto La Paila",
                "wiki": "Caripe",
                "category": "Cascada / Naturaleza",
                "location": "Caripe",
                "description": "Hermosa caída de agua rodeada de vegetación húmeda y cafetales en las montañas de Caripe."
            },
            {
                "name": "Catedral Nuestra Señora del Carmen",
                "wiki": "Catedral de Nuestra Señora del Carmen (Maturín)",
                "category": "Patrimonio Arquitectónico",
                "location": "Maturín",
                "description": "Una de las catedrales más grandes y modernas de Venezuela, de estilo neogótico con impresionantes vitrales."
            }
        ],
        "dishes": [
            {
                "name": "Sancocho de Cangrejo de Río y Guaraguara",
                "description": "Sopas tradicionales de las zonas fluviales y montañosas de Monagas.",
                "ingredients": "Cangrejo de río o guaraguara, ocumo, yuca, plátano verde, ají dulce"
            },
            {
                "name": "Casabe con Naiboa",
                "description": "Torta de casabe rellena con papelón rallado y queso blanco, horneada hasta derretirse.",
                "ingredients": "Casabe, papelón, queso blanco rallado, anís"
            },
            {
                "name": "Fresas y Café de Caripe",
                "description": "Productos emblemáticos del clima fresco de Caripe, junto a mermeladas artesanales.",
                "ingredients": "Café arábica de altura, fresas frescas, crema"
            }
        ],
        "traditions": [
            {
                "name": "El Baile del Mono de Caicara",
                "date_or_season": "28 de diciembre",
                "description": "Festividad de origen indígena chaima donde miles de personas bailan en fila tomadas de la cintura al ritmo de instrumentos tradicionales."
            },
            {
                "name": "Carnavales de Maturín",
                "date_or_season": "Febrero / Marzo",
                "description": "Conocidos como 'La Fiesta Grande de Oriente', con espectaculares desfiles de carrozas y comparsas."
            }
        ]
    },
    {
        "id": 16,
        "name": "Nueva Esparta",
        "capital": "La Asunción",
        "iso_code": "VE-O",
        "population": 580000,
        "surface": 1150,
        "region": "Región Insular",
        "phone_prefix": "0295",
        "latitude": 11.0333,
        "longitude": -63.8628,
        "geographic_location": "Único estado insular de Venezuela, ubicado en el mar Caribe al noreste del país. Está conformado por tres islas: Margarita (la mayor), Coche y Cubagua.",
        "climate": "Tropical cálido semiárido y soleado casi todo el año (26 °C a 33 °C), refrescado constantemente por los vientos alisios.",
        "economy": "Turismo nacional e internacional, Puerto Libre comercial, pesca artesanal e industrial y gastronomía.",
        "description": "Nueva Esparta, conocido mundialmente por la Isla de Margarita —la 'Perla del Caribe'—, es el principal destino playero de Venezuela. Ofrece más de 50 playas para todos los gustos, castillos coloniales frente al mar, la mística Laguna de La Restinga y una gastronomía marina excepcional.",
        "attractions": [
            {
                "name": "Playa El Agua y Playa Parguito",
                "wiki": "Playa El Agua",
                "category": "Playa",
                "location": "Isla de Margarita",
                "description": "Extensas playas bordeadas de palmeras, ideales para disfrutar del sol caribeño, el surf y la gastronomía costera."
            },
            {
                "name": "Parque Nacional Laguna de La Restinga",
                "wiki": "Parque nacional Laguna de La Restinga",
                "category": "Parque Nacional",
                "location": "Istmo de Margarita",
                "description": "Canales de manglares navegables en peñero que desembocan en una playa de 22 kilómetros cubierta de conchitas."
            },
            {
                "name": "Castillo de San Carlos de Borromeo",
                "wiki": "Castillo de San Carlos de Borromeo",
                "category": "Patrimonio Histórico",
                "location": "Pampatar",
                "description": "Fortaleza colonial del siglo XVII frente a la bahía de Pampatar, testigo de la historia pirata e independentista."
            },
            {
                "name": "Isla de Coche y Playa El Yaque",
                "wiki": "Isla de Coche",
                "category": "Playa / Deportes",
                "location": "Islas de Coche y Margarita",
                "description": "Aguas cristalinas y vientos constantes reconocidos entre los mejores destinos del mundo para kitesurf y windsurf."
            }
        ],
        "dishes": [
            {
                "name": "Pastel de Chucho",
                "description": "Obra maestra de la cocina margariteña creada con pescado guisado (chucho o raya), plátano maduro, papelón y queso.",
                "ingredients": "Chucho, plátano maduro, ají margariteño, papelón, queso"
            },
            {
                "name": "Empanadas de Cazón y Pabellón Margariteño",
                "description": "El clásico pabellón criollo pero con cazón guisado en lugar de carne mechada.",
                "ingredients": "Cazón, arroz, caraotas negras, tajadas de plátano maduro"
            },
            {
                "name": "Rompecolchón y Consomé de Chipichipi",
                "description": "Cóctel de mariscos frescos en vinagreta picante y caldo concentrado de almejas locales.",
                "ingredients": "Ostras, pulpo, calamar, pepitonas, chipichipi, limón, ají"
            }
        ],
        "traditions": [
            {
                "name": "Festividades de la Virgen del Valle",
                "date_or_season": "8 de septiembre",
                "description": "Patrona de Oriente y de los pescadores; incluye procesiones marítimas en peñeros adornados y misas en El Valle del Espíritu Santo."
            },
            {
                "name": "Galerón Margariteño y Diversiones",
                "date_or_season": "Todo el año",
                "description": "Cantos de décimas improvisadas con cuatro, mandolina y guitarra que narran la vida isleña."
            }
        ]
    },
    {
        "id": 17,
        "name": "Portuguesa",
        "capital": "Guanare",
        "iso_code": "VE-P",
        "population": 1050000,
        "surface": 15200,
        "region": "Región Centro-Occidental",
        "phone_prefix": "0257",
        "latitude": 9.0418,
        "longitude": -69.7421,
        "geographic_location": "Ubicado en el centro-occidente de Venezuela, en los Llanos Occidentales y el piedemonte andino. Limita al norte con Lara, al este con Cojedes, al sur con Barinas y al oeste con Trujillo.",
        "climate": "Tropical cálido de sabana en el llano (26 °C a 32 °C) y templado fresco en las montañas de Biscucuy y Chabasquén.",
        "economy": "Potencia agroindustrial de Venezuela: líder en producción de maíz, arroz, caña de azúcar, café, ajonjolí, sorgo y ganadería.",
        "description": "Portuguesa es el 'Granero de Venezuela' y la capital espiritual del país. En Guanare se encuentra la Basílica Menor Santuario Nacional de Nuestra Señora de Coromoto, Patrona de Venezuela, mientras que Acarigua y Araure forman un pujante eje agroindustrial rodeado de fértiles llanuras y montañas cafeteras.",
        "attractions": [
            {
                "name": "Santuario Nacional de Nuestra Señora de Coromoto",
                "wiki": "Basílica menor Santuario Nacional de Nuestra Señora de Coromoto",
                "category": "Turismo Religioso",
                "location": "Guanare",
                "description": "Imponente basílica moderna construida en el lugar de la aparición de la Patrona de Venezuela en 1652."
            },
            {
                "name": "Parque Nacional Dinira y Cascada de Chabasquén",
                "wiki": "Parque nacional Dinira",
                "category": "Parque Nacional",
                "location": "Zona alta andina de Portuguesa",
                "description": "Montañas frescas, ríos cristalinos y cafetales de altura en la frontera con Lara y Trujillo."
            },
            {
                "name": "Parque Musiú Carmelo y Plaza Bolívar de Guanare",
                "wiki": "Guanare",
                "category": "Urbano / Cultural",
                "location": "Acarigua y Guanare",
                "description": "Espacios emblemáticos de encuentro familiar y patrimonio histórico en las principales ciudades del estado."
            }
        ],
        "dishes": [
            {
                "name": "Cruzado Llanero",
                "description": "Sopa sustanciosa que combina carne de res y gallina con abundantes verduras criollas.",
                "ingredients": "Carne de res, gallina, yuca, ocumo, ñame, plátano verde, cilantro"
            },
            {
                "name": "Coporo Frito o Asado",
                "description": "Pescado típico de los ríos portugueseños servido con arepa, yuca y ensalada.",
                "ingredients": "Coporo fresco, sal, ajo, limón"
            },
            {
                "name": "Chicha de Maíz y Queso de Mano",
                "description": "Bebida refrescante de maíz pilado y quesos artesanales producidos en las fincas locales.",
                "ingredients": "Maíz, leche, azúcar, canela, queso fresco"
            }
        ],
        "traditions": [
            {
                "name": "Fiestas de la Virgen de Coromoto",
                "date_or_season": "8 y 11 de septiembre",
                "description": "Peregrinaciones nacionales hacia Guanare para conmemorar la aparición y coronación de la Patrona de Venezuela."
            },
            {
                "name": "Carnavales Turísticos de Páez (Acarigua)",
                "date_or_season": "Febrero / Marzo",
                "description": "Coloridos desfiles de carrozas, comparsas y festivales de música llanera."
            }
        ]
    },
    {
        "id": 18,
        "name": "Sucre",
        "capital": "Cumaná",
        "iso_code": "VE-R",
        "population": 1080000,
        "surface": 11800,
        "region": "Región Nor-Oriental",
        "phone_prefix": "0293",
        "latitude": 10.4539,
        "longitude": -64.1826,
        "geographic_location": "Ubicado en el extremo nororiental de Venezuela. Limita al norte con el mar Caribe, al este con el Golfo de Paria, al sur con Monagas y al oeste con Anzoátegui y el Golfo de Cariaco. Incluye las penínsulas de Araya y Paria.",
        "climate": "Tropical cálido y seco en Araya y Cumaná (27 °C a 33 °C), y húmedo selvático en la Península de Paria.",
        "economy": "Principal productor pesquero de Venezuela (sardina, atún), cacao fino de aroma (Paria), salinas de Araya, agricultura y turismo.",
        "description": "Sucre es cuna de la historia americana y paraíso costero de Venezuela. Su capital, Cumaná, fundada en 1515, es la ciudad más antigua de tierra firme en Sudamérica. El estado deslumbra con las playas vírgenes de la Península de Paria (Playa Medina), las salinas rosadas de Araya y los bosques nublados del Parque Nacional Península de Paria.",
        "attractions": [
            {
                "name": "Playa Medina y Península de Paria",
                "wiki": "Playa Medina",
                "category": "Playa / Ecoturismo",
                "location": "Municipio Arismendi",
                "description": "Considerada una de las playas más hermosas de Venezuela, rodeada de un bosque de cocoteros y aguas verde esmeralda."
            },
            {
                "name": "Castillo de San Antonio de la Eminencia",
                "wiki": "Castillo de San Antonio de la Eminencia",
                "category": "Patrimonio Histórico",
                "location": "Cumaná",
                "description": "Fortaleza colonial del siglo XVII en forma de estrella que domina la ciudad de Cumaná y el Golfo de Cariaco."
            },
            {
                "name": "Salinas de Araya y Castillo de Santiago",
                "wiki": "Península de Araya",
                "category": "Natural / Histórico",
                "location": "Península de Araya",
                "description": "Paisaje surrealista de lagunas salinas rosadas, ruinas de una fortaleza española del siglo XVII y playas solitarias."
            }
        ],
        "dishes": [
            {
                "name": "Sancocho de Pescado Sucrense",
                "description": "Sopa emblemática preparada con pescado fresco recién salido del mar, ají dulce y verduras.",
                "ingredients": "Pargo o carite, ocumo chino, yuca, plátano verde, ají dulce, limón"
            },
            {
                "name": "Chorizo Carupanero y Empanadas de Mejillón",
                "description": "Embutido artesanal especiado famoso en Carúpano y empanadas rellenas de mariscos frescos.",
                "ingredients": "Carne de cerdo, ajo, pimienta, mejillones, harina de maíz"
            },
            {
                "name": "Chocolate Artesanal de Paria",
                "description": "Elaborado con cacao criollo y trinitario de Paria, reconocido entre los mejores del mundo.",
                "ingredients": "Cacao fino de aroma de Paria, azúcar"
            }
        ],
        "traditions": [
            {
                "name": "Carnavales Internacionales de Carúpano",
                "date_or_season": "Febrero / Marzo",
                "description": "Uno de los carnavales más famosos de Venezuela, con música de steel band, comparsas y carrozas."
            },
            {
                "name": "Velorios de Cruz de Mayo y Fulías Orientales",
                "date_or_season": "Mayo",
                "description": "Encuentros comunitarios con cantos tradicionales acompañados de cuatro, mandolina y maracas."
            }
        ]
    },
    {
        "id": 19,
        "name": "Táchira",
        "capital": "San Cristóbal",
        "iso_code": "VE-S",
        "population": 1270000,
        "surface": 11100,
        "region": "Región de los Andes",
        "phone_prefix": "0276",
        "latitude": 7.7669,
        "longitude": -72.2250,
        "geographic_location": "Ubicado en el extremo suroccidental de Venezuela en la Cordillera de los Andes. Limita al norte con Zulia, al este con Mérida y Barinas, al sur con Apure y al oeste con Colombia (Norte de Santander).",
        "climate": "Templado de montaña en San Cristóbal y los pueblos andinos (15 °C a 24 °C), frío en los páramos (El Zumbador) y cálido en la zona norte y sur.",
        "economy": "Agricultura de montaña (hortalizas, café, fresa, papa), ganadería lechera, comercio fronterizo, industria cerámica y textil.",
        "description": "Táchira es tierra de montañas verdes, pueblos pulcros y gente laboriosa, conocida como la 'Ciudad de la Cordialidad' por su capital San Cristóbal. Sus paisajes abarcan desde los páramos neblinosos de El Zumbador y La Grita hasta encantadores pueblos como Peribeca y San Pedro del Río, además de ser cuna de grandes ciclistas y de la famosa Feria Internacional de San Sebastián.",
        "attractions": [
            {
                "name": "Pueblo Colonial de Peribeca",
                "wiki": "Peribeca",
                "category": "Pueblo Turístico",
                "location": "Municipio Capacho Nuevo",
                "description": "Pintoresco pueblo andino de calles empedradas, fachadas coloridas, artesanía y dulces tradicionales."
            },
            {
                "name": "Parque Nacional Chorro El Indio",
                "wiki": "Parque nacional Chorro El Indio",
                "category": "Parque Nacional",
                "location": "Cerca de San Cristóbal",
                "description": "Bosque nublado andino con una imponente cascada y miradores hacia el valle de San Cristóbal."
            },
            {
                "name": "San Pedro del Río y La Grita",
                "wiki": "La Grita",
                "category": "Patrimonio Cultural",
                "location": "Municipios Ayacucho y Jáuregui",
                "description": "Pueblos de arquitectura colonial impecable y santuario del Santo Cristo de La Grita."
            }
        ],
        "dishes": [
            {
                "name": "Pisca Andina Tachirense",
                "description": "Caldo aromático de papas, cilantro, cebollín, leche, queso ahumado y huevo, desayuno imprescindible en el Táchira.",
                "ingredients": "Papas, cilantro, cebollín, queso ahumado, leche, huevo"
            },
            {
                "name": "Pasteles Andinos",
                "description": "Empanadas de masa fina de harina de trigo fritas, rellenas de carne molida con arroz, queso o pollo.",
                "ingredients": "Harina de trigo, carne molida, arroz, huevo cocido, queso"
            },
            {
                "name": "Chicha Andina y Calentao",
                "description": "Chicha fermentada de maíz con papelón y piña, y el 'calentao', bebida caliente de miche con especias para el frío.",
                "ingredients": "Maíz, papelón, piña, miche andino, canela, clavos"
            }
        ],
        "traditions": [
            {
                "name": "Feria Internacional de San Sebastián (FISS)",
                "date_or_season": "Enero",
                "description": "Conocida como la 'Feria Gigante de América', incluye la Vuelta al Táchira en Bicicleta, desfiles y exposiciones."
            },
            {
                "name": "Peregrinación al Santo Cristo de La Grita",
                "date_or_season": "6 de agosto",
                "description": "Masiva manifestación de fe andina hacia la Basílica del Espíritu Santo en La Grita."
            }
        ]
    },
    {
        "id": 20,
        "name": "Trujillo",
        "capital": "Trujillo",
        "iso_code": "VE-T",
        "population": 860000,
        "surface": 7400,
        "region": "Región de los Andes",
        "phone_prefix": "0272",
        "latitude": 9.3667,
        "longitude": -70.4369,
        "geographic_location": "Ubicado en el occidente de Venezuela en la Cordillera de los Andes, con una pequeña salida al Lago de Maracaibo. Limita al norte con Zulia y Lara, al este con Portuguesa y Barinas, al sur con Mérida y Barinas, y al oeste con Zulia.",
        "climate": "Templado fresco de montaña en la mayor parte del estado (14 °C a 23 °C), frío en el páramo de Teta de Niquitao y cálido en la zona baja hacia el Lago.",
        "economy": "Agricultura (café, papa, fresa, piña, hortalizas), ganadería lechera, artesanía y turismo religioso y de montaña.",
        "description": "Trujillo es tierra de paz, fe y montañas serenas. Alberga el Monumento a la Virgen de la Paz —la estatua habitable más alta de América—, el encantador pueblo de Boconó ('El Jardín de Venezuela') y el santuario de Isnotú, cuna del beato Dr. José Gregorio Hernández.",
        "attractions": [
            {
                "name": "Monumento a la Virgen de la Paz",
                "wiki": "Monumento a la Virgen de la Paz",
                "category": "Monumento / Mirador",
                "location": "Peña de la Virgen, Trujillo",
                "description": "Imponente escultura de 46,7 metros con cinco miradores internos desde donde se divisa el Lago de Maracaibo y la Sierra Nevada."
            },
            {
                "name": "Santuario del Dr. José Gregorio Hernández en Isnotú",
                "wiki": "Isnotú",
                "category": "Turismo Religioso",
                "location": "Municipio Rafael Rangel",
                "description": "Lugar de nacimiento del 'Médico de los Pobres', con iglesia, museo y plaza de peregrinación nacional."
            },
            {
                "name": "Boconó y Monumento Natural Teta de Niquitao",
                "wiki": "Boconó",
                "category": "Pueblo / Montaña",
                "location": "Municipio Boconó",
                "description": "Valle andino de clima primaveral, ríos cristalinos, pueblos históricos como Niquitao y el pico más alto del estado (4.006 m)."
            }
        ],
        "dishes": [
            {
                "name": "Mojo Trujillano",
                "description": "Guiso cremoso de huevos revueltos con leche, queso blanco, ají dulce, tomate y cilantro, ideal para acompañar arepas de maíz o trigo.",
                "ingredients": "Huevos, leche, queso blanco, tomate, cebolla, cilantro, ají"
            },
            {
                "name": "Mondongo y Sopa de Arvejas",
                "description": "Platos calientes tradicionales de las mesas montañesas trujillanas.",
                "ingredients": "Arvejas, costilla de res o cerdo, papas, cilantro"
            },
            {
                "name": "Curruchete",
                "description": "Dulce tradicional de la noche de San Juan hecho con papelón derretido, queso fresco y pan o casabe.",
                "ingredients": "Papelón, queso blanco, pan duro, clavos de olor, canela"
            }
        ],
        "traditions": [
            {
                "name": "Romería de los Pastores de San Miguel de Boconó",
                "date_or_season": "Enero",
                "description": "Tradición centenaria con danzas, máscaras y cantos en honor a los Reyes Magos."
            },
            {
                "name": "Fiestas de Nuestra Señora de la Paz",
                "date_or_season": "24 de enero",
                "description": "Celebraciones patronales en la ciudad de Trujillo con misas, música andina y ferias."
            }
        ]
    },
    {
        "id": 21,
        "name": "Vargas",
        "capital": "La Guaira",
        "iso_code": "VE-W",
        "population": 385000,
        "surface": 1497,
        "region": "Región Capital",
        "phone_prefix": "0212",
        "latitude": 10.6000,
        "longitude": -66.9333,
        "geographic_location": "Oficialmente llamado Estado La Guaira, ubicado en la franja costera centro-norte de Venezuela. Limita al norte con el mar Caribe, al este con Miranda, al sur con Distrito Capital y Miranda, y al oeste con Aragua. Se extiende entre el mar Caribe y la vertiente norte del Parque Nacional Waraira Repano (El Ávila).",
        "climate": "Tropical cálido costero (26 °C a 33 °C) con brisa marina constante, y clima frío de montaña en Galipán y Carayaca.",
        "economy": "Actividad portuaria y aeroportuaria (Puerto de La Guaira y Aeropuerto Internacional Simón Bolívar de Maiquetía), turismo de playas, pesca y comercio.",
        "description": "Vargas (Estado La Guaira) es la puerta de entrada marítima y aérea de Venezuela. A pocos minutos de Caracas, ofrece una extensa franja de playas caribeñas desde Catia La Mar hasta Chuspa, el pintoresco pueblo de flores de Galipán en lo alto de El Ávila, y el renovado casco histórico colonial de La Guaira.",
        "attractions": [
            {
                "name": "Casco Histórico de La Guaira y Cinta Costera",
                "wiki": "La Guaira",
                "category": "Patrimonio Histórico / Urbano",
                "location": "La Guaira",
                "description": "Calles coloniales empedradas, la Casa Guipuzcoana, fortalezas históricas y un moderno malecón frente al Caribe."
            },
            {
                "name": "Pueblo de Galipán",
                "wiki": "Galipán",
                "category": "Pueblo de Montaña",
                "location": "Parque Nacional Waraira Repano",
                "description": "Pueblo de clima frío en la ladera norte de El Ávila famoso por sus cultivos de flores, fresas con crema y restaurantes con vista al mar."
            },
            {
                "name": "Playas de Los Caracas, Osma y Chuspa",
                "wiki": "Los Caracas",
                "category": "Playa",
                "location": "Costa este de La Guaira",
                "description": "Playas de aguas limpias, olas para surfear y ríos que desembocan en el mar, rodeadas de selva costera."
            }
        ],
        "dishes": [
            {
                "name": "Pescado Frito con Tostones y Ensalada Rayada",
                "description": "El clásico infaltable de los kioscos playeros guaireños: pargo, corocoro o catalana recién pescados.",
                "ingredients": "Pescado fresco, plátano verde, repollo, zanahoria, limón"
            },
            {
                "name": "Vuelve a la Vida y Fosforera",
                "description": "Cóctel de mariscos frescos y sopa marina vigorizante típica de la costa central.",
                "ingredients": "Camarones, calamares, pulpo, chipichipi, cebolla, cilantro, limón"
            },
            {
                "name": "Empanadas de Pescado y Cazón",
                "description": "Desayuno tradicional frente al mar en Macuto, Caraballeda y Naiguatá.",
                "ingredients": "Harina de maíz, cazón guisado, ají dulce, ajo"
            }
        ],
        "traditions": [
            {
                "name": "Diablos Danzantes de Naiguatá",
                "date_or_season": "Corpus Christi",
                "description": "Patrimonio Cultural Inmaterial de la Humanidad (UNESCO), reconocidos por sus coloridas máscaras de animales marinos y terrestres."
            },
            {
                "name": "Entierro de la Sardina de Naiguatá",
                "date_or_season": "Miércoles de Ceniza",
                "description": "Alegre comparsa satírica que despide el Carnaval con música, baile y disfraces."
            }
        ]
    },
    {
        "id": 22,
        "name": "Yaracuy",
        "capital": "San Felipe",
        "iso_code": "VE-U",
        "population": 740000,
        "surface": 7100,
        "region": "Región Centro-Occidental",
        "phone_prefix": "0254",
        "latitude": 10.3399,
        "longitude": -68.7425,
        "geographic_location": "Ubicado en el centro-occidente de Venezuela, en un fértil valle entre las sierras de Aroa y Nirgua. Limita al norte con Falcón, al este con Carabobo, al sur con Cojedes y al oeste con Lara.",
        "climate": "Tropical cálido húmedo en el valle del río Yaracuy (24 °C a 31 °C) y fresco en las montañas de Nirgua y Sierra de Aroa.",
        "economy": "Agricultura (caña de azúcar, maíz, aguacate, plátano, café, cacao, naranja), ganadería y turismo ecológico y místico.",
        "description": "Yaracuy es una tierra verde de mitos, leyendas y naturaleza exuberante. Famosa por el Monumento Natural Cerro María Lionza (Montaña de Sorte) y el Parque Nacional Yurubí, ofrece ríos cristalinos, parques botánicos como el Parque de la Exótica Flora Tropical y una rica tradición agrícola y cultural.",
        "attractions": [
            {
                "name": "Parque Nacional Yurubí",
                "wiki": "Parque nacional Yurubí",
                "category": "Parque Nacional",
                "location": "Cerca de San Felipe",
                "description": "Bosques nublados y ríos de aguas cristalinas como el área recreativa Leonor Bernabó, hogar del oso frontino y aves tropicales."
            },
            {
                "name": "Parque de la Exótica Flora Tropical",
                "wiki": "San Felipe (Venezuela)",
                "category": "Jardín Botánico",
                "location": "San Felipe",
                "description": "Jardín botánico de clase mundial con miles de especies de heliconias, orquídeas, palmas y fauna silvestre."
            },
            {
                "name": "Monumento Natural Cerro María Lionza (Montaña de Sorte)",
                "wiki": "Monumento natural Cerro María Lionza",
                "category": "Monumento Natural / Cultural",
                "location": "Chivacoa",
                "description": "Montaña sagrada de bosques húmedos y ríos, centro del culto sincrético más famoso de Venezuela."
            }
        ],
        "dishes": [
            {
                "name": "Bollitos Pelones y Hallacas de Quinchoncho",
                "description": "Platos tradicionales de la cocina yaracuyana preparados con ingredientes locales.",
                "ingredients": "Harina de maíz, carne guisada, quinchoncho, salsa de tomate"
            },
            {
                "name": "Sancocho de Gallina y Cachapa con Queso",
                "description": "Clásicos de las posadas y campos agrícolas del valle de Yaracuy.",
                "ingredients": "Gallina criolla, verduras, maíz tierno, queso fresco"
            },
            {
                "name": "Bollos de Maíz Tierno (Hallaquitas de Chicharrón)",
                "description": "Acompañante tradicional envuelto en hojas de maíz.",
                "ingredients": "Maíz tierno, chicharrón, sal, mantequilla"
            }
        ],
        "traditions": [
            {
                "name": "Baile en Candela (Montaña de Sorte)",
                "date_or_season": "12 de octubre",
                "description": "Ritual sincrético en honor a María Lionza donde creyentes caminan sobre brasas encendidas al son de tambores."
            },
            {
                "name": "Ferias de Mayo de San Felipe",
                "date_or_season": "Mayo",
                "description": "Una de las ferias más antiguas de Venezuela, con exposiciones agrícolas, ganaderas y eventos culturales."
            }
        ]
    },
    {
        "id": 23,
        "name": "Zulia",
        "capital": "Maracaibo",
        "iso_code": "VE-V",
        "population": 4300000,
        "surface": 63100,
        "region": "Región Zuliana",
        "phone_prefix": "0261",
        "latitude": 10.6545,
        "longitude": -71.6406,
        "geographic_location": "Ubicado en el extremo noroccidental de Venezuela, alrededor del inmenso Lago de Maracaibo. Limita al norte con el Golfo de Venezuela, al este con Falcón, Lara y Trujillo, al sur con Mérida y Táchira, y al oeste con Colombia (Sierra de Perijá y La Guajira).",
        "climate": "Tropical cálido y húmedo (28 °C a 36 °C) en la cuenca del lago, con lluvias intensas al sur del lago.",
        "economy": "Histórica potencia petrolera de Venezuela, mayor productor ganadero y lechero del país (Sur del Lago), agricultura (plátano, palma), pesca y comercio.",
        "description": "Zulia es el estado más poblado de Venezuela, tierra de sol radiante, gaita zuliana y orgullo regional inconfundible. Su territorio rodea el Lago de Maracaibo —el lago más grande de Sudamérica—, cruzado por el majestuoso Puente General Rafael Urdaneta, y alberga el fenómeno natural único del Relámpago del Catatumbo.",
        "attractions": [
            {
                "name": "Relámpago del Catatumbo",
                "wiki": "Relámpago del Catatumbo",
                "category": "Fenómeno Natural",
                "location": "Sur del Lago de Maracaibo",
                "description": "Récord Guinness mundial por la mayor concentración de relámpagos del planeta, visibles durante más de 200 noches al año."
            },
            {
                "name": "Puente General Rafael Urdaneta",
                "wiki": "Puente General Rafael Urdaneta",
                "category": "Arquitectura / Ingeniería",
                "location": "Lago de Maracaibo",
                "description": "Icónico puente atirantado de 8,6 kilómetros que une Maracaibo con la Costa Oriental del Lago."
            },
            {
                "name": "Basílica de Nuestra Señora de Chiquinquirá y Calle Carabobo",
                "wiki": "Basílica de Nuestra Señora de Chiquinquirá (Maracaibo)",
                "category": "Patrimonio Cultural",
                "location": "Maracaibo",
                "description": "Templo sagrado de 'La Chinita' y la colorida Calle Carabobo con arquitectura tradicional marabina."
            },
            {
                "name": "Laguna de Sinamaica",
                "wiki": "Laguna de Sinamaica",
                "category": "Natural / Cultural",
                "location": "Municipio Guajira",
                "description": "Poblado de palafitos del pueblo indígena añú que inspiró el nombre de Venezuela ('Pequeña Venecia')."
            }
        ],
        "dishes": [
            {
                "name": "Patacón Zuliano",
                "description": "Dos grandes tostones de plátano verde o maduro frito que sirven de pan para carne mechada, pollo o pernil, queso, jamón, repollo y salsas.",
                "ingredients": "Plátano verde o maduro, carne mechada, queso de mano, repollo, salsas"
            },
            {
                "name": "Mojito en Coco",
                "description": "Pescado desmechado (corvina o curvinata) guisado en leche de coco con ají dulce, cebolla y onoto.",
                "ingredients": "Pescado blanco, leche de coco, cebolla, ají dulce, pimentón, onoto"
            },
            {
                "name": "Tequeños, Pastelitos Maracuchos y Huevos Chimbos",
                "description": "Clásicos desayunos fritos y el famoso postre zuliano de yemas de huevo en almíbar con ron.",
                "ingredients": "Harina de trigo, queso blanco, yemas de huevo, azúcar, ron"
            }
        ],
        "traditions": [
            {
                "name": "Feria de La Chinita",
                "date_or_season": "18 de noviembre",
                "description": "La fiesta más grande del Zulia en honor a la Virgen de Chiquinquirá, con el famoso Amanecer Gaitero y el Juego de La Chinita en béisbol."
            },
            {
                "name": "La Gaita Zuliana",
                "date_or_season": "Octubre a diciembre",
                "description": "Género musical emblemático interpretado con furro, tambora, charrasca y cuatro, alma de la Navidad venezolana."
            }
        ]
    },
    {
        "id": 24,
        "name": "Distrito Capital",
        "capital": "Caracas",
        "iso_code": "VE-A",
        "population": 2250000,
        "surface": 433,
        "region": "Región Capital",
        "phone_prefix": "0212",
        "latitude": 10.4806,
        "longitude": -66.9036,
        "geographic_location": "Ubicado en un valle de la Cordillera de la Costa en el centro-norte de Venezuela. Limita al norte con el estado La Guaira (separado por el Parque Nacional Waraira Repano / El Ávila), y al este, sur y oeste con el estado Miranda.",
        "climate": "Tropical de montaña muy agradable, conocida como la ciudad de la 'eterna primavera' (18 °C a 28 °C).",
        "economy": "Sede de los poderes públicos nacionales, centro financiero, comercial, cultural, universitario y de servicios más importante del país.",
        "description": "El Distrito Capital alberga el corazón histórico y político de Caracas, capital de Venezuela y cuna del Libertador Simón Bolívar. Resguardada por la imponente silueta verde del Cerro El Ávila (Waraira Repano), combina arquitectura colonial, joyas del modernismo declaradas Patrimonio de la Humanidad (Ciudad Universitaria de la UCV), museos y una vibrante vida cultural.",
        "attractions": [
            {
                "name": "Parque Nacional Waraira Repano (Cerro El Ávila) y Teleférico",
                "wiki": "Parque nacional El Ávila",
                "category": "Parque Nacional",
                "location": "Norte de Caracas",
                "description": "Majestuosa montaña que separa Caracas del mar Caribe, con senderos de montaña y el teleférico Warairarepano hasta el Hotel Humboldt."
            },
            {
                "name": "Ciudad Universitaria de Caracas (UCV)",
                "wiki": "Ciudad Universitaria de Caracas",
                "category": "Patrimonio de la Humanidad",
                "location": "Parroquia San Pedro",
                "description": "Obra maestra de la arquitectura moderna diseñada por Carlos Raúl Villanueva, famosa por el Aula Magna y las Nubes de Calder."
            },
            {
                "name": "Plaza Bolívar, Casa Natal del Libertador y Panteón Nacional",
                "wiki": "Panteón Nacional de Venezuela",
                "category": "Patrimonio Histórico",
                "location": "Centro Histórico de Caracas",
                "description": "Eje histórico de la independencia venezolana donde reposan los restos de Simón Bolívar y próceres nacionales."
            }
        ],
        "dishes": [
            {
                "name": "Asado Negro Caraqueño",
                "description": "Muchacho redondo sellado en papelón caramelizado y cocinado lentamente en salsa oscura con vino y especias.",
                "ingredients": "Muchacho redondo, papelón, cebolla, ajo, ají dulce, vino tinto"
            },
            {
                "name": "Pabellón Criollo y Arepas (Reina Pepiada)",
                "description": "El plato nacional venezolano y la célebre arepa rellena de pollo mechado con aguacate y mayonesa nacida en Caracas.",
                "ingredients": "Harina de maíz, pollo, aguacate, mayonesa, carne mechada, caraotas, arroz, tajadas"
            },
            {
                "name": "Quesillo y Torta Tres Leches",
                "description": "Postres infaltables de las mesas y pastelerías tradicionales caraqueñas.",
                "ingredients": "Huevos, leche condensada, leche, azúcar caramelizada, vainilla"
            }
        ],
        "traditions": [
            {
                "name": "Patinatas Navideñas y Misas de Aguinaldo",
                "date_or_season": "Diciembre",
                "description": "Tradición caraqueña de madrugada con aguinaldos, gaitas, chocolate caliente y paseos en patines por bulevares y plazas."
            },
            {
                "name": "Procesión del Nazareno de San Pablo",
                "date_or_season": "Miércoles Santo",
                "description": "Multitudinaria procesión en la Basílica de Santa Teresa con miles de fieles vestidos de morado."
            }
        ]
    }
]

def main():
    data_dir = os.path.join(os.path.dirname(__file__), "..", "data")
    
    # Cargar imágenes existentes como fallback
    existing_images_path = os.path.join(data_dir, "images.json")
    existing_map = {}
    if os.path.exists(existing_images_path):
        with open(existing_images_path, "r", encoding="utf-8") as f:
            for item in json.load(f):
                existing_map[item["state"]] = item["url"]

    states_out = []
    attractions_out = []
    dishes_out = []
    traditions_out = []
    images_out = []

    print(f"Procesando {len(RICH_STATES)} estados y buscando fotos en Wikipedia...")

    for st in RICH_STATES:
        state_id = st["id"]
        state_name = st["name"]
        cover_url = existing_map.get(state_name)

        # Agregar imagen de portada principal a images_out
        if cover_url:
            images_out.append({
                "state_id": state_id,
                "state": state_name,
                "url": cover_url,
                "description": f"Vista representativa del estado {state_name}",
                "author_credit": "Wikimedia Commons"
            })

        # Procesar atracciones y buscar fotos reales en Wikipedia
        for attr in st["attractions"]:
            wiki_title = attr.get("wiki", attr["name"])
            img_url = fetch_wiki_image(wiki_title)
            time.sleep(0.15)  # Ser amables con la API de Wikipedia

            attractions_out.append({
                "state_id": state_id,
                "name": attr["name"],
                "description": attr["description"],
                "category": attr["category"],
                "location": attr["location"],
                "images": json.dumps([img_url]) if img_url else None
            })

            if img_url and img_url != cover_url:
                images_out.append({
                    "state_id": state_id,
                    "state": state_name,
                    "url": img_url,
                    "description": f"{attr['name']} - {state_name}",
                    "author_credit": "Wikimedia Commons"
                })
                if not cover_url:
                    cover_url = img_url

        # Procesar comidas típicas
        for dish in st["dishes"]:
            dishes_out.append({
                "state_id": state_id,
                "name": dish["name"],
                "description": dish["description"],
                "ingredients": dish["ingredients"]
            })

        # Procesar tradiciones
        for trad in st["traditions"]:
            traditions_out.append({
                "state_id": state_id,
                "name": trad["name"],
                "description": trad["description"],
                "date_or_season": trad["date_or_season"]
            })

        # Construir objeto de estado limpio
        states_out.append({
            "id": state_id,
            "name": state_name,
            "capital": st["capital"],
            "iso_code": st["iso_code"],
            "population": st["population"],
            "surface": st["surface"],
            "region": st["region"],
            "phone_prefix": st["phone_prefix"],
            "latitude": st["latitude"],
            "longitude": st["longitude"],
            "geographic_location": st["geographic_location"],
            "climate": st["climate"],
            "economy": st["economy"],
            "description": st["description"],
            "cover_image_url": cover_url
        })
        print(f"  ✓ {state_name}: {len(st['attractions'])} lugares, {len(st['dishes'])} comidas, {len(st['traditions'])} tradiciones")

    # Guardar todos los archivos JSON
    with open(os.path.join(data_dir, "states.json"), "w", encoding="utf-8") as f:
        json.dump(states_out, f, ensure_ascii=False, indent=2)

    with open(os.path.join(data_dir, "attractions.json"), "w", encoding="utf-8") as f:
        json.dump(attractions_out, f, ensure_ascii=False, indent=2)

    with open(os.path.join(data_dir, "dishes.json"), "w", encoding="utf-8") as f:
        json.dump(dishes_out, f, ensure_ascii=False, indent=2)

    with open(os.path.join(data_dir, "traditions.json"), "w", encoding="utf-8") as f:
        json.dump(traditions_out, f, ensure_ascii=False, indent=2)

    with open(os.path.join(data_dir, "images.json"), "w", encoding="utf-8") as f:
        json.dump(images_out, f, ensure_ascii=False, indent=2)

    print("\nResumen generado:")
    print(f"  Estados:     {len(states_out)}")
    print(f"  Atracciones: {len(attractions_out)}")
    print(f"  Comidas:     {len(dishes_out)}")
    print(f"  Tradiciones: {len(traditions_out)}")
    print(f"  Imágenes:    {len(images_out)}")

if __name__ == "__main__":
    main()
