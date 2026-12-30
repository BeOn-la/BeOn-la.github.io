# -*- coding: utf-8 -*-
# v2 · contenido según la presentación institucional final (dic 2026)
# ES: español neutro LatAm (tuteo). EN: inglés original del deck.

SOL_V2 = ["strategic-advisory", "upskilling", "pes", "econtent", "ecatalog", "estore", "retail-media", "digital-sales-tracking"]

ES_V2 = dict(
nav_sol="Soluciones", nav_entry="Por dónde empezar", nav_proof="Resultados",
eco_short="Digital Commerce Growth Ecosystem",
# HERO
hero_h1="Dos motores.<br><span class='grad-lt'>Una promesa.</span>",
hero_sub="<strong>BeOn dComm</strong> y <strong>BeOn AI</strong> impulsan el crecimiento hoy y construyen la ventaja de mañana para marcas y retailers de <strong>consumo masivo, belleza, farma y mascotas</strong>.",
hero_urgency="El crecimiento de mañana se decide hoy: quienes esperen serán superados por quienes se muevan ya.",
hero_cta1="Conoce el ecosistema", hero_cta2="Mira cómo funciona",
proof1="marcas acompañadas", proof4="partner, de punta a punta",
eng1_tag="Digital Commerce", eng1_line="La góndola se está moviendo online y hacia las respuestas de la IA.",
eng1_list=["Gana en la góndola digital y en la respuesta de la IA", "Mide, decide, arregla, ejecuta y amplifica sobre un mismo dato", "Empieza con una solución y conecta lo que rinde"],
eng1_cta="Ver BeOn dComm",
eng2_tag="AI-Augmented Commerce", eng2_line="Las decisiones comerciales se están rediseñando con IA.",
eng2_list=["Rediseña las decisiones comerciales con IA integrada", "Casos de uso, datos, procesos, soluciones y adopción", "Medido en decisiones e impacto en el P&amp;L, no en modelos implementados"],
eng2_cta="Ver BeOn AI",
base_label="Base compartida",
base_items="Un mismo dato · ADN comercial de las principales empresas de consumo · Upskilling y gestión del cambio · Agnósticos de tecnología",
marquee_items=["Consumo masivo","Belleza","Farma","Mascotas","·","BeOn dComm","Strategic Advisory","Upskilling","PeS · Digital Shelf Analytics","·","eContent PDP Booster","eCatalog","eStore Management","Retail Media Hub","Digital Sales Tracking","·","BeOn AI","AI-Augmented Commerce","·"],
marquee_hi=["BeOn dComm","eContent PDP Booster","BeOn AI"],
# POR QUÉ AHORA
wn_eyebrow="Por qué ahora",
wn_h2="La góndola ahora también es una respuesta.",
wn_p="Los compradores siguen buscando en la góndola del retailer. Ahora, además, les piden a los asistentes y agentes de IA que comparen y elijan por ellos.",
wn_y_h="Ayer · La góndola digital",
wn_y_list=["El comprador escribe una palabra clave en Amazon, Mercado Libre o noon", "El ranking, las imágenes y el precio ganan el clic", "La PDP tiene que convencer a una persona"],
wn_t_h="Hoy · La góndola digital y la respuesta",
wn_t_list=["El comprador le pregunta a Alexa, ChatGPT, Claude o Gemini", "La IA lee datos estructurados, reseñas y claims", "La respuesta recomienda una o dos marcas"],
wn_cards=[("Ser encontrado","Ranking de búsqueda y share of visibility en cada retailer."),("Ser elegido","Contenido orientado a la conversión que responde las preguntas reales del comprador."),("Ser recomendado","Contenido estructurado y listo para agentes, que la IA puede leer y citar.")],
wn_key_b="Gana dos veces:", wn_key="hoy las marcas tienen que ganar en la góndola digital y en la respuesta de la IA.",
# ECOSISTEMA
eco_eyebrow="BeOn dComm · Digital Commerce Growth Ecosystem",
eco_h2="Un ecosistema. Cinco prioridades.<br>Un mismo dato.",
eco_p="Crecimiento que se ve: en la góndola digital, en la respuesta de la IA y en tu P&amp;L. Los resultados alimentan el siguiente ciclo, y puedes entrar por cualquier etapa.",
eco_spine="Un mismo dato",
eco_hub="Cada prioridad se mide sobre el mismo dato, con un solo equipo de Customer Success.",
eco_nodes=[("01","Medir","Analítica de góndola digital y de ventas",[("PeS · Digital Shelf Analytics","pes"),("Digital Sales Tracking","digital-sales-tracking")]),
           ("02","Decidir","Dónde jugar, cómo ganar y qué construir",[("Strategic Advisory","strategic-advisory")]),
           ("03","Arreglar y crear","eContent · SEO / AEO · Voz del comprador",[("eContent PDP Booster","econtent")]),
           ("04","Ejecutar","Catálogo, sindicación y SLAs",[("eCatalog","ecatalog"),("eStore Management","estore")]),
           ("05","Amplificar","Playbook, forma de trabajo y Asset Factory",[("Retail Media Hub","retail-media")])],
base_prio="Base",
eco_base_p="Se conecta con tu PIM/DAM, tus agencias, tu BI, tu ERP, los equipos de los retailers y tu equipo comercial.",
promise_b="Nuestra promesa:", promise="Empieza por donde quieras. Conecta lo que rinde. Conserva lo que ya tienes.",
eco_ai="<strong>Todo, impulsado por IA.</strong> Integramos IA en cada solución del ecosistema, desde el contenido listo para agentes hasta las alertas automáticas de góndola digital. Además, <strong>acompañamos a tus equipos comerciales para que la adopten y obtengan el máximo valor</strong>.",
eco_ai_cta="Conoce BeOn AI",
# SOLUCIONES
sol_eyebrow="Soluciones BeOn dComm",
sol_h2="Cada solución, en una ficha.",
sol_p="Ordenadas de lo estratégico a lo táctico. Cada una funciona sola y se conecta con las demás y con lo que ya tienes.",
lbl_prob="El problema que resuelve", lbl_do="Qué hacemos", lbl_get="Qué obtienes", lbl_plug="Se conecta con", lbl_proof="Prueba",
sols={
"strategic-advisory":dict(prio="Decidir", name="Strategic Advisory", tagline="Decisiones claras: dónde jugar, cómo ganar y qué construir.",
  prob="No hay una estrategia omnicanal clara, ni prioridades ni un modelo operativo para ganar online.",
  do=["Evaluación de capacidades dComm IQ","Where to Play / How to Win","Asesoría en eGTM, plataformas y modelos de negocio (DTC, B2B, marketplaces)","JBP digital con retailers","Gestión del cambio"],
  get="Una hoja de ruta priorizada, un modelo operativo y las capacidades necesarias, con un plan de test &amp; learn.",
  plug="Tu plan anual, tus JBP y tu equipo directivo.",
  proof="Cadena de retail de mascotas: eCommerce en vivo en 4 meses y tienda de mayor facturación en el primer año. Royal Canin: plataforma multitienda lanzada en 5 meses."),
"upskilling":dict(prio="Base", name="Upskilling", tagline="Equipos que convierten la estrategia en resultados.",
  prob="Equipos sin un lenguaje digital común ni las habilidades para ejecutar online.",
  do=["dComm Black Belt Program: 5 cinturones, de White a Black","Vitamin Sessions con el equipo directivo","Playbooks por Canal y Retailer","Role-play con IA para validar la aplicación en el trabajo real"],
  get="Un lenguaje, herramientas y rutinas comunes entre Ventas, Marketing y eCommerce, para democratizar el Digital Commerce en toda la organización.",
  plug="Tu área de RR. HH., tu academia de ventas y tus programas de formación comercial.",
  proof="Programa modular dictado en español o inglés por BeOn Advisors; hasta 30 participantes por programa, con evaluación mediante role-play con IA."),
"pes":dict(prio="Medir", name="PeS · Digital Shelf Analytics", tagline="Ve cada fuga. Actúa en dos clics.",
  prob="Brechas de ejecución invisibles, inversión en retail media desperdiciada y equipos ahogados en datos.",
  do=["Seguimiento de disponibilidad, precio, promociones, salud del contenido, búsqueda y share of visibility","Alertas automáticas","Tableros dinámicos","Insights mensuales","Customer Success cercano"],
  get="Datos confiables y listos para actuar, con el máximo nivel de detalle: por retailer, marca y SKU.",
  plug="Tu BI, mediante tableros, FTP o API. Funciona sobre Microsoft Azure.",
  proof="Elegida por P&amp;G, Unilever, PepsiCo, SC Johnson y Danone, entre otras. +38 pp en el KPI de retailers clave; +20 pp de cumplimiento en salud del contenido."),
"econtent":dict(prio="Arreglar y crear", name="eContent PDP Booster", tagline="PDPs que convierten compradores y que la IA cita.",
  prob="PDPs que no convierten, no posicionan y son invisibles para los asistentes de IA.",
  do=["Auditoría y scorecard eContent IQ","Auditoría previa a la ejecución eContent Pulse","eContent Factory: imágenes de PDP, A+, Brand Stores, video e infografías","Copywriting SEO/AEO y traducciones","Voz del comprador (Voice of the Shopper)","Contenido listo para agentes de IA"],
  get="Contenido orientado a la conversión, que responde primero, posiciona en el buscador del retailer y puede ser citado por LLMs y agentes.",
  plug="Tu agencia creativa, tu brandbook, tus claims aprobados y tu PIM.",
  proof="Rediseño de PDP: puntaje 10/10 y mejora en el ranking de ventas. El contenido explica el 53% de la decisión final de compra entre los elementos de la PDP."),
"ecatalog":dict(prio="Ejecutar", name="eCatalog", tagline="Un catálogo completo y enriquecido, siempre sincronizado. One Source of Truth for Brands and Retail visual and copywriting eContent.",
  prob="Datos de producto dispersos entre PIM, DAM, planillas y retailers, con faltantes y assets desactualizados.",
  do=["Actualización de PIM/DAM","Chequeos de salud del catálogo","Plantillas de contenido por plataforma","Sincronización de criterios de éxito con las plataformas de seguimiento"],
  get="Un único catálogo listo para cada retailer, que alimenta todos los canales y todas las métricas.",
  plug="Tus herramientas y formas de trabajo actuales, y tus datos maestros.",
  proof="Expertos en PIM con plataforma propia (eCatalog), Salsify, Syndigo y STIBO; catálogo sincronizado con plataformas de seguimiento de fundamentals."),
"estore":dict(prio="Ejecutar", name="eStore Management", tagline="El contenido correcto, publicado en cada retailer.",
  prob="Contenido aprobado en casa matriz que nunca se publica, o se publica mal, en cada retailer.",
  do=["Sindicación automática (API, self-service), semiautomática y manual","Enlace con los equipos de contenido de cada plataforma","Actualizaciones permanentes","SLAs por tipo de asset"],
  get="Ejecución impecable y consistente entre plataformas y países, y mayor share of answer en LLMs y agentes.",
  plug="Tu relación con los retailers y sus equipos de contenido.",
  proof="Expertos certificados en Amazon SPN y Mercado Libre. Experiencia en Amazon, Mercado Libre, PeYa, noon, Boots y Droga Raia, y en cualquier retailer donde vendas."),
"retail-media":dict(prio="Amplificar", name="Retail Media Hub", tagline="Un modelo de retail media que tu equipo puede operar, con assets que ganan.",
  prob="Presupuestos de retail media que crecen rápido, sin un playbook claro, sin forma de trabajo definida ni creatividades listas para cada retailer.",
  do=["Retail Media Playbook: dónde invertir, formatos, presupuesto y KPIs","Consultoría de forma de trabajo entre marca, eCommerce, agencias y retailers","Retail Media Asset Factory: estáticos, GIF, video y landing pages","Auditorías de ejecución y seguimiento"],
  get="Un modelo de retail media repetible, assets listos para cada retailer a gran velocidad y campañas ejecutadas según lo planificado.",
  plug="Tu agencia de medios, tus cuentas de retail media y tus JBP.",
  proof="+24% de visibilidad de marca en Hair Care tras una negociación de JBP basada en datos."),
"digital-sales-tracking":dict(prio="Medir", name="Digital Sales Tracking", tagline="Una sola fuente de verdad, del sell-in al sell-out.",
  prob="Datos de sell-in, sell-out y stock dispersos entre retailers, distribuidores y planillas.",
  do=["Recolección, normalización y consolidación de datos","Tableros dinámicos de Mercado Libre, inventario y retail media","Resumen ejecutivo mensual","Sales Impact Model"],
  get="Decisiones más rápidas y basadas en datos, con KPIs de ejecución vinculados a las ventas.",
  plug="Tu ERP, tus distribuidores y tu BI.",
  proof="−80% de esfuerzo con 52 distribuidores; más de 50% menos de esfuerzo para integrar el sell-out de eTailers."),
},
sol_cta="Hablemos de esta solución",
# PUNTO DE ENTRADA
en_eyebrow="Por dónde empezar", en_h2="Encuentra tu punto de entrada.",
en_p="Empieza por el problema que hoy más te cuesta. Cada punto de entrada lleva naturalmente al siguiente.",
en_aria="Elige tu situación",
en_lbl_start="Empieza con", en_lbl_first="Primer entregable", en_lbl_next="Siguiente paso natural", en_quote="Si dices…",
entries=[("“No tenemos un plan omnicanal claro.”","strategic-advisory","Evaluación de capacidades dComm IQ + hoja de ruta","Upskilling + las soluciones que prioriza la hoja de ruta"),
 ("“A nuestro equipo todavía le falta músculo digital.”","upskilling","dComm Black Belt Program + Vitamin Sessions","Strategic Advisory y aplicación en el trabajo"),
 ("“Estamos perdiendo ventas y no sabemos dónde.”","pes","Mapa de fugas por retailer, marca y SKU","eContent PDP Booster o eCatalog, según dónde esté la fuga"),
 ("“Nuestras PDPs no convierten y la IA no nos recomienda.”","econtent","Auditoría eContent Pulse + PDPs piloto con voz del comprador y SEO/AEO","eCatalog + eStore Management para escalar; PeS para medir"),
 ("“El contenido está bien en nuestro PIM y mal en el retailer.”","ecatalog+estore","Chequeo de salud del catálogo + plan de sindicación","PeS para monitorear el cumplimiento"),
 ("“El retail media crece sin un playbook.”","retail-media","Retail Media Playbook + forma de trabajo","Asset Factory para ejecutar; PeS para hacer seguimiento"),
 ("“Nuestros datos viven en 50 planillas.”","digital-sales-tracking","Una sola fuente de verdad + tablero dinámico mensual","Strategic Advisory para convertir los datos en decisiones")],
wk_eyebrow="Formas de trabajar", wk_h="Dos formas de trabajar con nosotros.",
wk_p="Elige cuánto quieres conectar. Pasa de una a otra a medida que crecen tus capacidades.",
wk_what="Qué", wk_for="Para quién", wk_ex="Ejemplo",
ways=[("PLUG-IN","Potencia lo que ya tienes","Una solución que se suma a tu equipo, tu agencia o tu PIM.","Organizaciones con capacidades instaladas que quieren fortalecer un eslabón.","PeS alimentando tu BI; eStore Management trabajando desde tu PIM."),
      ("CONNECTED","Conecta lo que rinde","Dos o más soluciones sobre un mismo dato, con un solo equipo de Customer Success.","Empresas que escalan online sin sumar headcount.","eContent PDP Booster + eCatalog + eStore Management + PeS para crecer en Amazon y Mercado Libre.")],
wk_key_b="Un solo equipo:", wk_key="sea cual sea el modelo, tienes un mismo dato y un solo set de KPIs.",
# PRUEBAS
pf_eyebrow="Resultados", pf_h2="Resultados que se ven en la góndola y en las ventas.",
pf_p="Algunos casos de marcas y retailers que acompañamos.",
proof=[("+24%","de visibilidad de marca en Hair Care tras una negociación de JBP basada en datos.","PeS · Strategic Advisory"),
       ("+38 pp","en el KPI de contenido en Farmatodo (+20 pp en títulos).","PeS · eContent PDP Booster"),
       ("−80%","de esfuerzo para consolidar datos de 52 distribuidores.","Digital Sales Tracking"),
       ("10/10","de puntaje de PDP, con mejora en el ranking de ventas.","eContent PDP Booster"),
       ("5 meses","para lanzar el ecosistema de Royal Canin: +100 tiendas y +2.800 dueños de mascotas.","Strategic Advisory"),
       ("#1","Cadena de retail de mascotas: su tienda online fue la de mayor facturación en el primer año y duplicó sus ventas en el segundo.","Strategic Advisory")],
pf_note="Experiencia en Amazon, Mercado Libre, PeYa, noon, Boots y Droga Raia, entre muchos otros.",
# BeOn AI
ai_eyebrow="BeOn AI · AI-Augmented Commerce",
ai_h2="IA que se ve en tu P&amp;L.",
ai_p="La IA comercial no falla por la tecnología. Falla por cinco razones previas, y todas son de gestión. Rediseñamos los procesos comerciales con IA para lograr mejores decisiones, más agilidad y mejores resultados de negocio.",
ai_p2="No entregamos una herramienta: diseñamos una nueva forma de gestionar el negocio y acompañamos su adopción hasta que genera resultados tangibles. Lo medimos por la calidad de las decisiones comerciales y su impacto en el P&amp;L, no por la cantidad de casos implementados.",
ai_vs=[("Pilotos aislados que no escalan","Procesos de decisión rediseñados, que la organización usa"),
       ("Medir modelos desplegados y horas ahorradas","Medir decisiones comerciales y su impacto en el P&amp;L"),
       ("Proveedores con sesgo hacia su propia plataforma","Agnósticos de tecnología: seleccionamos por honorarios y sin exclusividad"),
       ("Un proveedor que implementa y se va","Un proceso que se sostiene y mejora en el tiempo")],
ai_bridge="<strong>El mismo método de asesoría impulsa los dos motores.</strong> Nuestro know-how con equipos comerciales construyó el ecosistema dComm; ahora ese mismo método ayuda a la industria a adoptar la IA: empezar donde más rinde, conectar con lo que ya tienes, un mismo dato y personas que lo sostienen.",
ai_areas_h="Cinco causas de fracaso · cinco áreas de trabajo",
lbl_why="Por qué falla",
ai_why=["Se eligen casos por lo que la tecnología puede mostrar, no por lo que mueve el P&amp;L.",
        "Fuentes en silos, datos maestros que no coinciden y métricas sin una única definición.",
        "La herramienta se monta sobre la forma de trabajar de siempre; nadie rediseñó quién decide, con qué información y cuándo.",
        "Compras sesgadas por el proveedor, integraciones incompletas y dependencia de una sola plataforma.",
        "Roles, rituales e incentivos no cambian: la herramienta funciona, pero el equipo sigue decidiendo como antes."],
ai_stats=[("95%","de los pilotos de IA generativa no muestra un impacto medible en el P&amp;L","MIT Project NANDA, 2025"),
          ("42%","de las empresas abandonó la mayoría de sus iniciativas de IA antes de llegar a producción","S&amp;P Global Market Intelligence, 2025"),
          ("21%","rediseñó sus procesos de trabajo, el factor más asociado al impacto de la IA en el EBIT","McKinsey, State of AI, 2025"),
          ("6%","de las empresas reporta un valor económico significativo de la IA","WEF–McKinsey, ene. 2026")],
ai_stats_note="El cuello de botella no es la tecnología: es todo lo que tiene que pasar alrededor para cambiar una decisión que impacta en el negocio.",
ai_rules_h="Cinco reglas de trabajo que protegen la inversión",
ai_rules=[("Empezar enfocado","Primero un canal o cliente clave. Ampliamos con evidencia, no con promesas."),
          ("Medir por decisiones","La unidad de valor es la decisión comercial y su impacto en el P&amp;L, no los modelos desplegados."),
          ("La IA asiste, el humano decide","Cada decisión clave tiene un responsable, con reglas claras sobre qué se automatiza y qué no."),
          ("Adopción desde el día uno","Ningún módulo empieza sin un dueño del proceso, un responsable de datos y usuarios con nombre."),
          ("Una decisión en cada etapa","Cada módulo termina con una recomendación go/no-go. Se aprueba paso a paso.")],
ai_offer_eyebrow="Sin costo · sin compromiso",
ai_offer_t="AI Commercial Opportunity Assessment",
ai_offer_p="En cinco semanas identificamos el primer proceso de decisión comercial donde la IA genera impacto en tu P&amp;L.",
ai_steps=[("Semana 1","Working session de 90 minutos con el liderazgo comercial para mapear los procesos de decisión candidatos."),
          ("Semanas 2–4","Evaluación: entrevistas con el equipo, matriz de impacto en el P&amp;L vs. factibilidad y revisión de datos y sistemas."),
          ("Semana 5","Propuesta: el primer proceso a abordar, con Proof of Value o arquitectura de la solución.")],
ai_cta="Solicitar el assessment",
# NOSOTROS
ab_h2="ADN comercial.<br>Un gran equipo.",
ab_p1="Somos un equipo de <strong>especialistas en digital commerce, ventas e IA</strong> que ha liderado organizaciones comerciales dentro de las principales compañías de consumo del mundo.",
ab_p2="Somos el único actor en la mesa cuyo interés está alineado con el del cliente en la decisión de compra: anteponemos el negocio a la tecnología y te acompañamos hasta que los resultados se reflejan en tus ventas.",
figs=[("+40","años de experiencia en consumo masivo entre los socios fundadores"),("4","oficinas: Argentina, México, Chile y España"),("+35","profesionales de digital commerce y consultoría comercial"),("10","años acompañando la transformación comercial en consumo masivo y consumer health")],
why4=[("target","Gestión comercial desde adentro","Lideramos organizaciones comerciales en las principales empresas de consumo: sabemos dónde están los puntos de dolor, cómo se arman los planes y cómo ejecutar con excelencia."),
      ("chart","10 años de transformación comercial","Una década en transformación comercial omnicanal, rediseño de procesos y gestión del cambio para P&amp;G, Unilever, PepsiCo, Colgate, Kimberly-Clark, Sanofi, Beiersdorf, Softys y Genomma Lab."),
      ("spark","Capacidad técnica con mirada comercial","Capacidades propias de datos, arquitectura e integración, y socios técnicos calificados, para que cada solución sea comercialmente relevante, técnicamente viable y adoptable en la operación."),
      ("star","Independencia con reglas claras","En la selección trabajamos por honorarios, sin exclusividad y con criterios transparentes. Separamos la selección de la implementación.")],
ab_off="Oficinas", ab_off_p="Equipos y clientes globales, desde cuatro oficinas.",
offices=[("Santiago","Chile","Miraflores 130, Piso 22<br>Región Metropolitana (8320215)",False),
         ("Buenos Aires","Argentina","Jujuy 294, 3er piso, Acassuso<br>(B1641CCF)",True),
         ("Ciudad de México","México","Circuito Cirujanos 42<br>Naucalpan de Juárez (53100)",False),
         ("Madrid","España","C/ Joaquín Zurita 32<br>Boadilla del Monte (28660)",False)],
# DOS PUERTAS
dr_eyebrow="Próximos pasos", dr_h2="Empecemos donde más rinde.",
dr_p="Dos puertas, una sola forma de trabajar: un primer paso enfocado, y escalar solo con evidencia.",
doors=[("dcomm","Entrada por la góndola digital · piloto AEO + SEO",
        [("Working session corta","60 minutos con tus líderes de eCommerce, Ventas y Marketing para elegir retailers y SKUs prioritarios."),
         ("Piloto · PDP Booster con SEO + AEO","PDPs prioritarias optimizadas con copy SEO/AEO, voz del comprador y contenido listo para agentes."),
         ("Piloto · brechas de eKPIs","Share of search, visibilidad y share of answer en asistentes de IA vs. una línea base, para decidir el siguiente módulo.")],
        "Quiero empezar con BeOn dComm","dcomm"),
       ("ai","AI Commercial Opportunity Assessment · sin costo, sin compromiso",
        [("Semana 1 · Working session","90 minutos con el liderazgo comercial para mapear los procesos de decisión candidatos."),
         ("Semanas 2–4 · Evaluación","Entrevistas, matriz de impacto en el P&amp;L vs. factibilidad y revisión de datos y sistemas."),
         ("Semana 5 · Propuesta","El primer proceso a abordar: Proof of Value o arquitectura de la solución.")],
        "Quiero el assessment de BeOn AI","ai")],
dr_need_b="Lo que necesitamos:", dr_need="un sponsor en el liderazgo comercial y acceso a quienes hoy toman las decisiones.",
topics=[("dcomm","BeOn dComm · empezar con un piloto")]+[(s,None) for s in SOL_V2]+[("ai","BeOn AI · AI Commercial Opportunity Assessment"),("other","Otro")],
)

EN_V2 = dict(
nav_sol="Solutions", nav_entry="Where to start", nav_proof="Results",
eco_short="Digital Commerce Growth Ecosystem",
hero_h1="Two engines.<br><span class='grad-lt'>One promise.</span>",
hero_sub="<strong>BeOn dComm</strong> and <strong>BeOn AI</strong> drive growth today and build tomorrow's advantage for <strong>CPG, Beauty, Pharma and Pet Care</strong> brands and retailers.",
hero_urgency="Tomorrow's growth is decided today: companies that wait will be leapfrogged by those that move now.",
hero_cta1="Explore the ecosystem", hero_cta2="Watch how it works",
proof1="brands supported", proof4="partner, end-to-end",
eng1_tag="Digital Commerce", eng1_line="The shelf is moving online and into AI answers.",
eng1_list=["Win on the digital shelf and in the AI answer","Measure, decide, fix, execute and amplify on one data spine","Start with one solution; connect what pays"],
eng1_cta="See BeOn dComm",
eng2_tag="AI-Augmented Commerce", eng2_line="Commercial decisions are being redesigned with AI.",
eng2_list=["Redesign commercial decisions with AI built in","Use cases, data, process, solutions and adoption","Measured in decisions and P&amp;L impact, not models deployed"],
eng2_cta="See BeOn AI",
base_label="Shared foundation",
base_items="One data spine · Commercial DNA from leading CPG companies · Upskilling and Change Management · Vendor-agnostic",
marquee_items=["CPG","Beauty","Pharma","Pet Care","·","BeOn dComm","Strategic Advisory","Upskilling","PeS · Digital Shelf Analytics","·","eContent PDP Booster","eCatalog","eStore Management","Retail Media Hub","Digital Sales Tracking","·","BeOn AI","AI-Augmented Commerce","·"],
marquee_hi=["BeOn dComm","eContent PDP Booster","BeOn AI"],
wn_eyebrow="Why now",
wn_h2="The shelf is now also an answer.",
wn_p="Shoppers still search the retailer's shelf. Now they also ask AI assistants and agents to compare and choose for them.",
wn_y_h="Yesterday · The digital shelf",
wn_y_list=["The shopper types a keyword on Amazon, Mercado Libre or noon","Ranking, images and price win the click","The PDP has to convince a person"],
wn_t_h="Today · The digital shelf and the answer",
wn_t_list=["The shopper asks Alexa, ChatGPT, Claude or Gemini","The AI reads structured data, reviews and claims","The answer recommends one or two brands"],
wn_cards=[("Be found","Search ranking and share of visibility on every retailer."),("Be chosen","Conversion-driven content that answers real shopper questions."),("Be recommended","Structured, agent-ready content that AI can read and cite.")],
wn_key_b="Win twice:", wn_key="brands now have to win on the digital shelf and in the AI answer.",
eco_eyebrow="BeOn dComm · Digital Commerce Growth Ecosystem",
eco_h2="One ecosystem. Five priorities.<br>One data spine.",
eco_p="Growth you can see — on the digital shelf, in the answer, in your P&amp;L. Results feed the next cycle, and you can enter at any stage.",
eco_spine="One data spine",
eco_hub="Every priority measured on the same data, with one Customer Success team.",
eco_nodes=[("01","Measure","Digital Shelf &amp; Sales Analytics",[("PeS · Digital Shelf Analytics","pes"),("Digital Sales Tracking","digital-sales-tracking")]),
           ("02","Decide","Where to play, how to win and what to build",[("Strategic Advisory","strategic-advisory")]),
           ("03","Fix &amp; create","eContent · SEO / AEO · Voice of the Shopper",[("eContent PDP Booster","econtent")]),
           ("04","Execute","Catalog, syndication and SLAs",[("eCatalog","ecatalog"),("eStore Management","estore")]),
           ("05","Amplify","Playbook, ways of working and Asset Factory",[("Retail Media Hub","retail-media")])],
base_prio="Foundation",
eco_base_p="Plugs into your PIM/DAM, agencies, BI, ERP, retailer teams and commercial team.",
promise_b="Our promise:", promise="Start anywhere. Connect what pays. Keep what you already have.",
eco_ai="<strong>All powered by AI.</strong> AI runs through every solution in the ecosystem — from agent-ready content to automated digital shelf alerts. And <strong>we help your commercial teams adopt it and get the most out of it</strong>.",
eco_ai_cta="Discover BeOn AI",
sol_eyebrow="BeOn dComm solutions",
sol_h2="Every solution, on one page.",
sol_p="Ordered from strategic to tactical. Each one works on its own and plugs into the others and into what you already have.",
lbl_prob="The problem it solves", lbl_do="What we do", lbl_get="What you get", lbl_plug="Plugs into", lbl_proof="Proof",
sols={
"strategic-advisory":dict(prio="Decide", name="Strategic Advisory", tagline="Clear choices: where to play, how to win and what to build.",
  prob="No clear omnichannel strategy, priorities or operating model to win online.",
  do=["dComm IQ capability assessment","Where to Play / How to Win","eGTM, platform and business-model advisory (DTC, B2B, marketplaces)","Digital JBP with retailers","Change management"],
  get="A prioritized roadmap, an operating model and the capabilities required, with a test &amp; learn plan.",
  plug="Your annual plan, your JBPs and your leadership team.",
  proof="Pet retail chain: eCommerce live in 4 months and top-grossing store in year 1. Royal Canin: multi-store platform launched in 5 months."),
"upskilling":dict(prio="Foundation", name="Upskilling", tagline="Teams that turn strategy into results.",
  prob="Teams without a shared digital language or the skills to execute online.",
  do=["dComm Black Belt Program: 5 belts, White to Black","Vitamin Sessions with the Lead Team","Channel and Retailer Playbooks","AI role-play to validate real-world application"],
  get="A common language, tools and routines across Sales, Marketing and eCommerce — democratizing Digital Commerce across the organization.",
  plug="Your HR, sales academy and commercial training programs.",
  proof="Modular program delivered in English or Spanish by BeOn Advisors; up to 30 participants per program, with AI role-play assessment."),
"pes":dict(prio="Measure", name="PeS · Digital Shelf Analytics", tagline="See every leak. Act in two clicks.",
  prob="Invisible execution gaps, wasted retail media and teams drowning in data.",
  do=["Tracking of availability, price, promo, content health, search and share of visibility","Automated alerts","Dynamic dashboards","Monthly insights","Hands-on Customer Success"],
  get="Reliable, ready-to-act data at maximum granularity, by retailer, brand and SKU.",
  plug="Your BI, via dashboards, FTP or API. Runs on Microsoft Azure.",
  proof="Chosen by P&amp;G, Unilever, PepsiCo, SC Johnson and Danone, among others. +38pp KPI on key retailers; +20pp content health compliance."),
"econtent":dict(prio="Fix &amp; create", name="eContent PDP Booster", tagline="PDPs that convert shoppers and get cited by AI.",
  prob="PDPs that don't convert, don't rank and are invisible to AI assistants.",
  do=["eContent IQ audit &amp; scorecard","eContent Pulse pre-execution audit","eContent Factory: PDP images, A+, Brand Stores, video, infographics","SEO/AEO copywriting &amp; translations","Voice of the Shopper","Agent-ready content"],
  get="Conversion-driven, answer-first content that ranks on retailer search and can be cited by LLMs and agents.",
  plug="Your creative agency, brandbook, approved claims and PIM.",
  proof="PDP redesign: 10/10 score with sales rank improvement. Content drives 53% of the final purchase decision among PDP elements."),
"ecatalog":dict(prio="Execute", name="eCatalog", tagline="One complete, enriched catalog, always in sync. One Source of Truth for Brands and Retail visual and copywriting eContent.",
  prob="Product data scattered across PIM, DAM, spreadsheets and retailers, with gaps and outdated assets.",
  do=["PIM/DAM updates","Catalog health checks","Content templates per platform","Sync of success criteria with tracking platforms"],
  get="A single, retailer-ready catalog that feeds every channel and every metric.",
  plug="Your current tools and ways of working, and your master data.",
  proof="PIM experts in our own platform (eCatalog), Salsify, Syndigo and STIBO; catalog sync with tracking platforms for fundamentals tracking."),
"estore":dict(prio="Execute", name="eStore Management", tagline="The right content, live on every retailer.",
  prob="Content approved at HQ that never goes live, or goes live wrong, on each retailer.",
  do=["Automatic (API, self-service), semi-automatic and manual syndication","Liaison with platform content teams","Ongoing updates","SLAs by asset type"],
  get="Flawless, consistent execution across platforms and countries, and a stronger share of answer in LLMs and agents.",
  plug="Your retailer relationships and their content teams.",
  proof="Amazon SPN and Mercado Libre certified experts. Experience on Amazon, Mercado Libre, PeYa, noon, Boots and Droga Raia, and on any retailer you sell on."),
"retail-media":dict(prio="Amplify", name="Retail Media Hub", tagline="A retail media model your team can run, with assets that win.",
  prob="Fast-growing retail media budgets without a clear playbook, ways of working or retailer-ready creative.",
  do=["Retail Media Playbook: where to invest, formats, budget and KPIs","Way of Working consultancy across brand, eCommerce, agencies and retailers","Retail Media Asset Factory: static, GIF, video and landing pages","Execution audits and tracking"],
  get="A repeatable retail media model, retailer-ready assets at speed, and campaigns executed as planned.",
  plug="Your media agency, your retailer media accounts and your JBPs.",
  proof="+24% brand visibility in Hair Care after a data-led JBP negotiation."),
"digital-sales-tracking":dict(prio="Measure", name="Digital Sales Tracking", tagline="One source of truth, from sell-in to sell-out.",
  prob="Sell-in, sell-out and stock data scattered across retailers, distributors and spreadsheets.",
  do=["Data collection, normalization and consolidation","Dynamic Mercado Libre, inventory and retail media dashboards","Monthly executive summary","Sales Impact Model"],
  get="Faster, data-driven decisions, with execution KPIs linked to sales.",
  plug="Your ERP, distributors and BI.",
  proof="−80% effort across 52 distributors; 50%+ less effort integrating eTailer sell-out."),
},
sol_cta="Let's talk about this solution",
en_eyebrow="Where to start", en_h2="Find your entry point.",
en_p="Start with the problem that costs you most today. Each entry point leads naturally to the next.",
en_aria="Choose your situation",
en_lbl_start="Start with", en_lbl_first="First deliverable", en_lbl_next="Natural next step", en_quote="If you are saying…",
entries=[("“We lack a clear omnichannel plan.”","strategic-advisory","dComm IQ capability assessment + roadmap","Upskilling + the solutions the roadmap prioritizes"),
 ("“Our team doesn't have the digital muscle yet.”","upskilling","dComm Black Belt Program + Vitamin Sessions","Strategic Advisory and on-the-job application"),
 ("“We're losing sales and can't see where.”","pes","Leak map by retailer, brand and SKU","eContent PDP Booster or eCatalog, where the leak is"),
 ("“Our PDPs don't convert, and AI doesn't recommend us.”","econtent","eContent Pulse audit + pilot PDPs with VoC and SEO/AEO","eCatalog + eStore Management to scale; PeS to measure"),
 ("“Content is right in our PIM and wrong on the retailer.”","ecatalog+estore","Catalog health check + syndication plan","PeS to monitor compliance"),
 ("“Retail media is growing without a playbook.”","retail-media","Retail Media Playbook + ways of working","Asset Factory to execute; PeS to track"),
 ("“Our data lives in 50 spreadsheets.”","digital-sales-tracking","Single source of truth + monthly dynamic dashboard","Strategic Advisory to turn data into decisions")],
wk_eyebrow="Ways to work", wk_h="Two ways to work with us.",
wk_p="Choose how much you want to connect. Move from one to the other as your capabilities grow.",
wk_what="What", wk_for="For", wk_ex="Example",
ways=[("PLUG-IN","Boost what you already have","One solution added to your team, agency or PIM.","Organizations with installed capabilities that want to strengthen one link.","PeS feeding your BI; eStore Management working from your PIM."),
      ("CONNECTED","Connect what pays","Two or more solutions on one data spine, with one Customer Success team.","Companies scaling online without adding headcount.","eContent PDP Booster + eCatalog + eStore Management + PeS to grow on Amazon and Mercado Libre.")],
wk_key_b="One team:", wk_key="whatever the model, you get one data spine and one set of KPIs.",
pf_eyebrow="Results", pf_h2="Results you can see on the shelf and in sales.",
pf_p="A few cases from the brands and retailers we support.",
proof=[("+24%","brand visibility in Hair Care after a data-led JBP negotiation.","PeS · Strategic Advisory"),
       ("+38pp","content KPI at Farmatodo (+20pp on titles).","PeS · eContent PDP Booster"),
       ("−80%","effort consolidating data from 52 distributors.","Digital Sales Tracking"),
       ("10/10","PDP score, with sales rank improvement.","eContent PDP Booster"),
       ("5 months","to launch the Royal Canin ecosystem: +100 stores and +2,800 pet owners.","Strategic Advisory"),
       ("#1","Pet retail chain: its online store was top-grossing in year 1 and doubled sales in year 2.","Strategic Advisory")],
pf_note="Experience on Amazon, Mercado Libre, PeYa, noon, Boots and Droga Raia, among many others.",
ai_eyebrow="BeOn AI · AI-Augmented Commerce",
ai_h2="AI that shows up in your P&amp;L.",
ai_p="Commercial AI doesn't fail because of technology. It fails for five prior reasons — all of them management. We redesign commercial processes with AI for better decisions, more agility and better business results.",
ai_p2="We don't deliver a tool: we design a new way of managing the business and support its adoption until it delivers tangible results. We measure it by the quality of commercial decisions and their P&amp;L impact, not by the number of use cases deployed.",
ai_vs=[("Isolated pilots that don't scale","Redesigned decision processes the organization actually uses"),
       ("Measuring models deployed and hours saved","Measuring commercial decisions and their P&amp;L impact"),
       ("Vendors biased towards their own platform","Vendor-agnostic: we select on a fee basis, without exclusivity"),
       ("A vendor that implements and leaves","A process that is sustained and improves over time")],
ai_bridge="<strong>One advisory method powers both engines.</strong> Our know-how with commercial teams built the dComm ecosystem; now the same method helps the industry adopt AI: start where it pays most, plug into what you already have, one data spine, and people who make it stick.",
ai_areas_h="Five root causes · five areas of work",
lbl_why="Why it fails",
ai_why=["Cases selected on what technology can show, not on what moves the P&amp;L.",
        "Siloed data sources, mismatched master data and metrics without a single definition.",
        "The tool is overlaid onto the existing way of working; no one redesigned who decides, with what information, and when.",
        "Vendor-biased purchasing, incomplete integrations and single-platform dependency.",
        "Roles, rituals and incentives stay the same: the tool works, but the team keeps deciding as before."],
ai_stats=[("95%","of generative AI pilots show no measurable impact on the P&amp;L","MIT Project NANDA, 2025"),
          ("42%","of companies abandoned most of their AI initiatives before reaching production","S&amp;P Global Market Intelligence, 2025"),
          ("21%","redesigned their work processes, the factor most associated with AI impact on EBIT","McKinsey, State of AI, 2025"),
          ("6%","of companies report significant economic value from AI","WEF–McKinsey, Jan. 2026")],
ai_stats_note="The bottleneck is not technology. It's everything that needs to happen around it to change a decision that impacts the business.",
ai_rules_h="Five working rules that protect the investment",
ai_rules=[("Start focused","One key channel or client first. We expand based on evidence, not promises."),
          ("Measure by decisions","The unit of value is the commercial decision and its P&amp;L impact, not the models deployed."),
          ("AI assists, human decides","Every key decision has an owner, with clear rules on what is automated and what is not."),
          ("Adoption from day one","No module starts without a process owner, data lead and named users."),
          ("A decision at every sign-off","Each module ends with a go/no-go recommendation. Approved step by step.")],
ai_offer_eyebrow="Free · no commitment",
ai_offer_t="AI Commercial Opportunity Assessment",
ai_offer_p="In five weeks we identify the first commercial decision process where AI impacts your P&amp;L.",
ai_steps=[("Week 1","90-minute working session with Commercial Leadership to map candidate decision processes."),
          ("Weeks 2–4","Assessment: team interviews, P&amp;L impact vs. feasibility matrix, data and systems review."),
          ("Week 5","Proposal: the first process to address, with a Proof of Value or Solution Architecture.")],
ai_cta="Request the assessment",
ab_h2="Commercial DNA.<br>One great team.",
ab_p1="We are a team of <strong>digital commerce, sales and AI specialists</strong> who have led commercial organizations inside the world's leading consumer goods companies.",
ab_p2="We are the only actor at the table whose interest is aligned with the client's in the purchase decision: business before technology, and we stay with you until results show up in your sales.",
figs=[("+40","years of CPG experience among founding partners"),("4","offices: Argentina, Mexico, Chile and Spain"),("+35","digital commerce &amp; commercial consulting professionals"),("10","years supporting commercial transformation in FMCG and Consumer Health")],
why4=[("target","Commercial management from the inside","We have led commercial organizations in leading CPG companies: we know where the pain points are, how plans are built and how to execute with excellence."),
      ("chart","10 years of commercial transformation","A decade in omnichannel commercial transformation, process redesign and change management for P&amp;G, Unilever, PepsiCo, Colgate, Kimberly-Clark, Sanofi, Beiersdorf, Softys and Genomma Lab."),
      ("spark","Technical capability with commercial insight","Proprietary data, architecture and integration capabilities, plus qualified technical partners — so every solution is commercially relevant, technically viable and operationally adoptable."),
      ("star","Independence with clear rules","In selection, we work on client fees, without exclusivity and with transparent criteria. We separate selection from implementation.")],
ab_off="Offices", ab_off_p="Global teams and clients, from four offices.",
offices=[("Santiago","Chile","Miraflores 130, Floor 22<br>Metropolitan Region (8320215)",False),
         ("Buenos Aires","Argentina","Jujuy 294, 3rd Floor, Acassuso<br>(B1641CCF)",True),
         ("Mexico City","Mexico","Circuito Cirujanos 42<br>Naucalpan de Juárez (53100)",False),
         ("Madrid","Spain","C/ Joaquín Zurita 32<br>Boadilla del Monte (28660)",False)],
dr_eyebrow="Next steps", dr_h2="Let's start where it pays most.",
dr_p="Two doors, one way of working: a focused first step, and scale only with evidence.",
doors=[("dcomm","Digital Shelf entry · AEO + SEO pilot",
        [("Short working session","60 minutes with your eCommerce, Sales and Marketing leads to choose priority retailers and SKUs."),
         ("Pilot · PDP Booster with SEO + AEO","Priority PDPs optimized with SEO/AEO copy, Voice of the Shopper and agent-ready content."),
         ("Pilot · eKPI gaps","Share of search, visibility and share of answer in AI assistants vs. a baseline, to decide the next module.")],
        "Start with BeOn dComm","dcomm"),
       ("ai","AI Commercial Opportunity Assessment · free, no commitment",
        [("Week 1 · Working session","90 minutes with Commercial Leadership to map candidate decision processes."),
         ("Weeks 2–4 · Assessment","Team interviews, P&amp;L impact vs. feasibility matrix, data and systems review."),
         ("Week 5 · Proposal","The first process to address: Proof of Value or Solution Architecture.")],
        "Request the BeOn AI assessment","ai")],
dr_need_b="What we need:", dr_need="a sponsor in your commercial leadership and access to the people who make today's decisions.",
topics=[("dcomm","BeOn dComm · start with a pilot")]+[(s,None) for s in SOL_V2]+[("ai","BeOn AI · AI Commercial Opportunity Assessment"),("other","Other")],
)

# ── v14 · SEO / AEO (dic 2026) ─────────────────────────────────────────
# México dice "anaquel digital"; Chile y Argentina, "góndola digital": se usan ambas.
ES_V2.update(
meta_title="BeOn | Digital Commerce e IA para marcas de consumo masivo",
meta_desc="Consultora de Digital Commerce e IA para marcas y retailers de consumo masivo, belleza, farma y mascotas: góndola y anaquel digital, Amazon y Mercado Libre, retail media, SEO/AEO e IA comercial.",
hero_kw="Digital Commerce e IA para consumo masivo, belleza, farma y mascotas",
nav_faq="Preguntas frecuentes",
wn_p="Los compradores siguen buscando en la góndola (o anaquel) digital del retailer. Ahora, además, les piden a asistentes y agentes de IA como ChatGPT, Gemini o Claude que comparen y elijan por ellos.",
wn_y_list=["El comprador escribe una palabra clave en Amazon, Mercado Libre, Walmart o noon", "El ranking, las imágenes y el precio ganan el clic", "La PDP tiene que convencer a una persona"],
fq_eyebrow="Preguntas frecuentes",
fq_h2="Respuestas directas para líderes de eCommerce, ventas y marketing.",
fq_p="Lo que más nos preguntan directores comerciales, de eCommerce y de marketing de marcas y retailers.",
faq=[
("¿Qué es BeOn?",
 "BeOn es una consultora de Digital Commerce e IA para marcas y retailers de consumo masivo, belleza, farma y mascotas. Trabaja con dos motores: <strong>BeOn dComm</strong>, un ecosistema de soluciones para ganar en la góndola (o anaquel) digital y en las respuestas de la IA, y <strong>BeOn AI</strong>, que rediseña las decisiones comerciales con IA. Tiene oficinas en Argentina, Chile, México y España."),
("¿Cómo logro que ChatGPT, Gemini o Claude recomienden mi marca?",
 "Con contenido de producto completo, estructurado y que responde primero las preguntas reales del comprador. Esa práctica se conoce como AEO o GEO: optimización para motores de respuesta y motores generativos. BeOn la aplica con eContent PDP Booster (copy SEO/AEO, voz del comprador y contenido listo para agentes de IA) y mide el share of answer en asistentes de IA contra una línea base."),
("¿Qué es la góndola digital (anaquel digital) y cómo se mide?",
 "Es el conjunto de páginas de producto, resultados de búsqueda y posiciones donde el comprador encuentra tu marca en cada retailer online. Se mide con disponibilidad, precio, promociones, salud del contenido, ranking de búsqueda y share of visibility. PeS · Digital Shelf Analytics de BeOn sigue esos KPIs por retailer, marca y SKU, con alertas automáticas y tableros dinámicos."),
("¿Cómo mejoro mis fichas de producto (PDP) en Amazon y Mercado Libre?",
 "Audita cada PDP contra los criterios del retailer y las búsquedas reales del comprador; luego optimiza títulos, imágenes, bullets, A+ y descripciones con SEO y AEO, y asegúrate de que se publiquen bien en cada plataforma. BeOn lo hace con eContent PDP Booster y eStore Management: un rediseño reciente llevó una PDP a un puntaje de 10/10 y mejoró su ranking de ventas."),
("¿Cómo armo una estrategia de retail media que rinda?",
 "Define dónde invertir, en qué formatos, con qué presupuesto y con qué KPIs; alinea la forma de trabajar entre marca, eCommerce, agencias y retailers, y produce creatividades listas para cada retailer. Retail Media Hub de BeOn reúne el playbook, la consultoría de forma de trabajo y una Asset Factory. Un JBP negociado con datos logró +24% de visibilidad de marca en Hair Care."),
("¿Cómo consolido sell-in, sell-out e inventario de retailers y distribuidores?",
 "Con una sola fuente de verdad que recolecte, normalice y consolide los datos en un tablero dinámico. Digital Sales Tracking de BeOn lo hace para Mercado Libre, inventario y retail media, con un resumen ejecutivo mensual, y redujo 80% el esfuerzo de consolidar datos de 52 distribuidores."),
("¿Cómo capacito a mi equipo comercial en Digital Commerce?",
 "Con un programa práctico y un lenguaje común entre Ventas, Marketing y eCommerce. El dComm Black Belt Program de BeOn tiene 5 cinturones, de White a Black; suma Vitamin Sessions para el equipo directivo, Playbooks por Canal y Retailer, y role-play con IA para validar la aplicación en el trabajo real."),
("¿Cómo implemento IA en el área comercial con impacto en el P&amp;L?",
 "Empieza por una decisión comercial concreta, no por la tecnología: elige el caso que mueve el P&amp;L, ordena los datos, rediseña quién decide y con qué información, y asegura la adopción desde el día uno. BeOn AI ofrece un AI Commercial Opportunity Assessment sin costo, de cinco semanas, para identificar ese primer proceso."),
("¿Tengo que cambiar mi PIM, mi agencia o mis herramientas?",
 "No. Las soluciones de BeOn se conectan con tu PIM/DAM, tus agencias, tu BI, tu ERP y los equipos de los retailers. Puedes empezar con una sola solución (Plug-in) o conectar varias sobre un mismo dato (Connected). BeOn es agnóstico de tecnología."),
("¿En qué países y retailers trabaja BeOn?",
 "BeOn acompaña a marcas globales y regionales desde Argentina, Chile, México y España, con equipos y clientes globales. Tiene experiencia en Amazon, Mercado Libre, PeYa, noon, Boots y Droga Raia, entre muchos otros, y expertos certificados en Amazon SPN y Mercado Libre."),
("¿Por dónde empiezo y en cuánto tiempo veo resultados?",
 "Por el problema que hoy más te cuesta. La entrada habitual es una working session de 60 minutos y un piloto acotado, por ejemplo PDP Booster con SEO + AEO, medido contra una línea base. En IA, el assessment dura cinco semanas. Escalas solo con evidencia."),
],
)
ES_V2['sols']['econtent']['prob']="PDPs que no convierten, no posicionan en el buscador del retailer y son invisibles para asistentes de IA como ChatGPT, Gemini o Claude."
ES_V2['sols']['econtent']['do'][3]="Copywriting SEO/AEO (GEO) y traducciones"
ES_V2['sols']['pes']['tagline']="Analítica de góndola digital: ve cada fuga y actúa en dos clics."

EN_V2.update(
meta_title="BeOn | Digital Commerce & AI for CPG, Beauty, Pharma & Pet Care",
meta_desc="Digital Commerce and AI consultancy for CPG, Beauty, Pharma and Pet Care brands and retailers: digital shelf analytics, Amazon and Mercado Libre, retail media, SEO/AEO content and commercial AI.",
hero_kw="Digital Commerce &amp; AI for CPG, Beauty, Pharma and Pet Care",
nav_faq="FAQ",
wn_p="Shoppers still search the retailer's digital shelf. Now they also ask AI assistants and agents like ChatGPT, Gemini or Claude to compare and choose for them.",
wn_y_list=["The shopper types a keyword on Amazon, Mercado Libre, Walmart or noon","Ranking, images and price win the click","The PDP has to convince a person"],
fq_eyebrow="FAQ",
fq_h2="Straight answers for eCommerce, sales and marketing leaders.",
fq_p="What commercial, eCommerce and marketing directors at brands and retailers ask us most.",
faq=[
("What is BeOn?",
 "BeOn is a Digital Commerce and AI consultancy for CPG, Beauty, Pharma and Pet Care brands and retailers. It works with two engines: <strong>BeOn dComm</strong>, a solutions ecosystem to win on the digital shelf and in AI answers, and <strong>BeOn AI</strong>, which redesigns commercial decisions with AI. It has offices in Argentina, Chile, Mexico and Spain."),
("How do I get ChatGPT, Gemini or Claude to recommend my brand?",
 "With complete, structured product content that answers real shopper questions first. This is known as AEO or GEO: answer engine and generative engine optimization. BeOn applies it through eContent PDP Booster (SEO/AEO copy, Voice of the Shopper and agent-ready content) and measures share of answer in AI assistants against a baseline."),
("What is the digital shelf and how is it measured?",
 "It is the set of product pages, search results and positions where shoppers find your brand on each online retailer. It is measured through availability, price, promotions, content health, search ranking and share of visibility. BeOn's PeS · Digital Shelf Analytics tracks these KPIs by retailer, brand and SKU, with automated alerts and dynamic dashboards."),
("How do I improve my product pages (PDPs) on Amazon and Mercado Libre?",
 "Audit each PDP against retailer criteria and real shopper searches; then optimize titles, images, bullets, A+ and descriptions for SEO and AEO, and make sure they go live correctly on every platform. BeOn does this with eContent PDP Booster and eStore Management: a recent redesign took a PDP to a 10/10 score with sales rank improvement."),
("How do I build a retail media strategy that pays off?",
 "Define where to invest, which formats, what budget and which KPIs; align ways of working across brand, eCommerce, agencies and retailers; and produce retailer-ready creative. BeOn's Retail Media Hub brings together the playbook, way-of-working consultancy and an Asset Factory. A data-led JBP delivered +24% brand visibility in Hair Care."),
("How do I consolidate sell-in, sell-out and inventory from retailers and distributors?",
 "With a single source of truth that collects, normalizes and consolidates data into a dynamic dashboard. BeOn's Digital Sales Tracking does this for Mercado Libre, inventory and retail media, with a monthly executive summary, and cut the effort of consolidating data from 52 distributors by 80%."),
("How do I train my commercial team in Digital Commerce?",
 "With a hands-on program and a shared language across Sales, Marketing and eCommerce. BeOn's dComm Black Belt Program has 5 belts, White to Black, plus Vitamin Sessions for the Lead Team, Channel and Retailer Playbooks, and AI role-play to validate real-world application."),
("How do I implement AI in the commercial function with P&amp;L impact?",
 "Start with a specific commercial decision, not the technology: pick the case that moves the P&amp;L, get the data in order, redesign who decides and with what information, and secure adoption from day one. BeOn AI offers a free five-week AI Commercial Opportunity Assessment to identify that first process."),
("Do I need to replace my PIM, agency or tools?",
 "No. BeOn's solutions plug into your PIM/DAM, agencies, BI, ERP and retailer teams. You can start with one solution (Plug-in) or connect several on one data spine (Connected). BeOn is vendor-agnostic."),
("Which countries and retailers does BeOn work with?",
 "BeOn supports global and regional brands from Argentina, Chile, Mexico and Spain, with global teams and clients. It has experience on Amazon, Mercado Libre, PeYa, noon, Boots and Droga Raia, among many others, and certified Amazon SPN and Mercado Libre experts."),
("Where do I start, and how soon will I see results?",
 "With the problem that costs you most today. The usual entry is a 60-minute working session and a focused pilot, such as PDP Booster with SEO + AEO, measured against a baseline. On AI, the assessment takes five weeks. You scale only with evidence."),
],
)
EN_V2['sols']['econtent']['prob']="PDPs that don't convert, don't rank on retailer search and are invisible to AI assistants like ChatGPT, Gemini or Claude."
EN_V2['sols']['econtent']['do'][3]="SEO/AEO (GEO) copywriting &amp; translations"
EN_V2['sols']['pes']['tagline']="Digital shelf analytics: see every leak, act in two clicks."

# ── v15 · ajustes de Matías (08/12/2026) ───────────────────────────────
ES_V2['ai_steps']=[("Semana 1","Working session de 90 minutos con el liderazgo comercial para mapear los procesos de decisión candidatos."),
                   ("Semanas 2–4","Evaluación: entrevistas con el equipo, matriz de impacto en el P&amp;L vs. factibilidad."),
                   ("Semana 5","Propuesta: el primer proceso a abordar junto con los objetivos de negocio a alcanzar con la intervención.")]
ES_V2['doors'][1][2][1]=("Semanas 2–4 · Evaluación","Entrevistas con el equipo, matriz de impacto en el P&amp;L vs. factibilidad.")
ES_V2['doors'][1][2][2]=("Semana 5 · Propuesta","El primer proceso a abordar junto con los objetivos de negocio a alcanzar con la intervención.")
EN_V2['ai_steps']=[("Week 1","90-minute working session with Commercial Leadership to map candidate decision processes."),
                   ("Weeks 2–4","Assessment: team interviews, P&amp;L impact vs. feasibility matrix."),
                   ("Week 5","Proposal: the first process to address, together with the business objectives the intervention will achieve.")]
EN_V2['doors'][1][2][1]=("Weeks 2–4 · Assessment","Team interviews, P&amp;L impact vs. feasibility matrix.")
EN_V2['doors'][1][2][2]=("Week 5 · Proposal","The first process to address, together with the business objectives the intervention will achieve.")
# v15b · textos EN del assessment dictados por Matías (08/12)
EN_V2['ai_steps']=[("Week 1","Working session. 90 minutes with Commercial Leadership to map target decision processes."),
                   ("Weeks 2–4","Assessment. Team interviews, P&amp;L impact vs. feasibility matrix."),
                   ("Week 5","Proposal. The first process to address, with clear business objectives behind the intervention.")]
EN_V2['doors'][1][2][0]=("Week 1 · Working session","90 minutes with Commercial Leadership to map target decision processes.")
EN_V2['doors'][1][2][1]=("Weeks 2–4 · Assessment","Team interviews, P&amp;L impact vs. feasibility matrix.")
EN_V2['doors'][1][2][2]=("Week 5 · Proposal","The first process to address, with clear business objectives behind the intervention.")
# v16 · conexión entre motores y bajadas (Matías, 08/12)
ES_V2.update(
eng1_line="Haz crecer tus ventas y capacidades digitales.",
eng2_line="IA que se ve en tu P&amp;L.",
base_label="Dos motores con raíz en una profunda experiencia en gestión de negocios.",
base_items="Nuestro know-how con equipos comerciales construyó el ecosistema dComm. Ahora, el mismo método ayuda a la industria a adoptar la IA en su forma de trabajar.",
ai_bridge="<strong>Dos motores con raíz en una profunda experiencia en gestión de negocios.</strong> Nuestro know-how con equipos comerciales construyó el ecosistema dComm. Ahora, el mismo método ayuda a la industria a adoptar la IA en su forma de trabajar.",
)
EN_V2.update(
eng1_line="Grow your digital sales and capabilities.",
eng2_line="AI that shows in your P&amp;L.",
ai_h2="AI that shows in your P&amp;L.",
base_label="Two engines rooted in a profound business management expertise.",
base_items="Our know-how with commercial teams built the dComm ecosystem. Now the same method helps the industry adopt AI in its way of working.",
ai_bridge="<strong>Two engines rooted in a profound business management expertise.</strong> Our know-how with commercial teams built the dComm ecosystem. Now the same method helps the industry adopt AI in its way of working.",
)
# v17 · ajustes de Matías (09/12) con la presentación corta ES
_b_es="Nuestro know-how con equipos comerciales construyó el ecosistema dComm. Ahora, el mismo método ayuda a la industria a adoptar la IA en su forma de trabajar omnicanal."
_b_en="Our know-how with commercial teams built the dComm ecosystem. Now the same method helps the industry adopt AI in its omnichannel way of working."
ES_V2.update(base_items=_b_es, ai_bridge="<strong>Dos motores con raíz en una profunda experiencia en gestión de negocios.</strong> "+_b_es,
  pf_p="Cada solución se mide en resultados de negocio. Una selección de resultados públicos de clientes.",
  proof=[("+24%","de visibilidad de marca tras negociaciones de JBP basadas en datos.","PeS · Strategic Advisory"),
         ("+38 pp","en el KPI de eContent en plataformas clave regionales.","PeS · eContent PDP Booster"),
         ("−80%","de esfuerzo en procesar sell-out, sell-in, stock y shares de retailers.","Digital Sales Tracking"),
         ("10/10","de score de PDP y crecimiento sostenido en ventas y búsqueda tras el rediseño SEO/AEO.","eContent PDP Booster"),
         ("5 meses","para diseñar y lanzar un ecosistema multimarca: +100 tiendas y +2.800 partners en el año 1.","Strategic Advisory"),
         ("Tienda #1","La tienda online fue la de mayor facturación en el año 1 y duplicó las ventas en el año 2.","Strategic Advisory")],
  pf_note="Experiencia en retail global: Amazon, Mercado Libre, PeYa, noon, Boots y Droga Raia, entre muchos otros. Trabajamos con todos los retailers que importan para tu negocio.")
EN_V2.update(base_items=_b_en, ai_bridge="<strong>Two engines rooted in a profound business management expertise.</strong> "+_b_en,
  pf_p="Every solution is measured in business results. A selection of public client results.",
  proof=[("+24%","brand visibility after data-led JBP negotiations.","PeS · Strategic Advisory"),
         ("+38pp","eContent KPI on key regional platforms.","PeS · eContent PDP Booster"),
         ("−80%","effort processing retailer sell-out, sell-in, stock and shares.","Digital Sales Tracking"),
         ("10/10","PDP score and sustained growth in sales and search after the SEO/AEO redesign.","eContent PDP Booster"),
         ("5 months","to design and launch a multi-brand ecosystem: +100 stores and +2,800 partners in year 1.","Strategic Advisory"),
         ("#1 store","The online store was top-grossing in year 1 and doubled sales in year 2.","Strategic Advisory")],
  pf_note="Global retail experience: Amazon, Mercado Libre, PeYa, noon, Boots and Droga Raia, among many others. We work with every retailer that matters to your business.")
ES_V2['ai_steps'][0]=("Semana 1","Working session de 90 minutos con el liderazgo comercial para mapear los procesos de decisión candidatos para intervenir.")
ES_V2['doors'][1][2][0]=("Semana 1 · Working session","90 minutos con el liderazgo comercial para mapear los procesos de decisión candidatos para intervenir.")
ES_V2['figs'][3]=("10","años acompañando la transformación comercial en consumo masivo, belleza, consumer health y pet care.")
EN_V2['figs'][3]=("10","years supporting commercial transformation in FMCG, Beauty, Consumer Health and Pet Care.")
# sin oficinas visibles: se muestra presencia global
ES_V2['figs'][1]=("4","países con equipos propios, al servicio de clientes globales")
EN_V2['figs'][1]=("4","countries with our own teams, serving global clients")
# coherencia con los casos anonimizados de la presentación
ES_V2['sols']['strategic-advisory']['proof']="Cadena de retail de mascotas: tienda online n.º 1 en facturación en el año 1, con ventas duplicadas en el año 2. Ecosistema multimarca diseñado y lanzado en 5 meses."
EN_V2['sols']['strategic-advisory']['proof']="Pet retail chain: #1 online store by revenue in year 1, with sales doubled in year 2. Multi-brand ecosystem designed and launched in 5 months."
ES_V2['sols']['retail-media']['proof']="+24% de visibilidad de marca tras negociaciones de JBP basadas en datos."
EN_V2['sols']['retail-media']['proof']="+24% brand visibility after data-led JBP negotiations."
ES_V2['sols']['digital-sales-tracking']['proof']="−80% de esfuerzo en procesar sell-out, sell-in, stock y shares de retailers; más de 50% menos de esfuerzo para integrar el sell-out de eTailers."
EN_V2['sols']['digital-sales-tracking']['proof']="−80% effort processing retailer sell-out, sell-in, stock and shares; 50%+ less effort integrating eTailer sell-out."
ES_V2['sols']['pes']['proof']="Elegida por P&amp;G, Unilever, PepsiCo, SC Johnson y Danone, entre otras. +38 pp en el KPI de eContent en plataformas clave regionales; +20 pp de cumplimiento en salud del contenido."
EN_V2['sols']['pes']['proof']="Chosen by P&amp;G, Unilever, PepsiCo, SC Johnson and Danone, among others. +38pp eContent KPI on key regional platforms; +20pp content health compliance."
def _faq(L, i, new): q,_=L['faq'][i]; L['faq'][i]=(q,new)
_faq(ES_V2,0,"BeOn es una consultora de Digital Commerce e IA para marcas y retailers de consumo masivo, belleza, farma y mascotas, con equipos y clientes globales. Trabaja con dos motores: <strong>BeOn dComm</strong>, un ecosistema de soluciones para ganar en la góndola (o anaquel) digital y en las respuestas de la IA, y <strong>BeOn AI</strong>, que rediseña las decisiones comerciales con IA.")
_faq(EN_V2,0,"BeOn is a Digital Commerce and AI consultancy for CPG, Beauty, Pharma and Pet Care brands and retailers, with global teams and clients. It works with two engines: <strong>BeOn dComm</strong>, a solutions ecosystem to win on the digital shelf and in AI answers, and <strong>BeOn AI</strong>, which redesigns commercial decisions with AI.")
_faq(ES_V2,4,"Define dónde invertir, en qué formatos, con qué presupuesto y con qué KPIs; alinea la forma de trabajar entre marca, eCommerce, agencias y retailers, y produce creatividades listas para cada retailer. Retail Media Hub de BeOn reúne el playbook, la consultoría de forma de trabajo y una Asset Factory. Las negociaciones de JBP basadas en datos lograron +24% de visibilidad de marca.")
_faq(EN_V2,4,"Define where to invest, which formats, what budget and which KPIs; align ways of working across brand, eCommerce, agencies and retailers; and produce retailer-ready creative. BeOn's Retail Media Hub brings together the playbook, way-of-working consultancy and an Asset Factory. Data-led JBP negotiations delivered +24% brand visibility.")
_faq(ES_V2,5,"Con una sola fuente de verdad que recolecte, normalice y consolide los datos en un tablero dinámico. Digital Sales Tracking de BeOn lo hace para Mercado Libre, inventario y retail media, con un resumen ejecutivo mensual, y redujo 80% el esfuerzo de procesar sell-out, sell-in, stock y shares de retailers.")
_faq(EN_V2,5,"With a single source of truth that collects, normalizes and consolidates data into a dynamic dashboard. BeOn's Digital Sales Tracking does this for Mercado Libre, inventory and retail media, with a monthly executive summary, and cut the effort of processing retailer sell-out, sell-in, stock and shares by 80%.")
_faq(ES_V2,9,"BeOn acompaña a marcas globales y regionales con equipos y clientes globales. Tiene experiencia en Amazon, Mercado Libre, PeYa, noon, Boots y Droga Raia, entre muchos otros, trabaja con todos los retailers que importan para tu negocio y cuenta con expertos certificados en Amazon SPN y Mercado Libre.")
_faq(EN_V2,9,"BeOn supports global and regional brands with global teams and clients. It has experience on Amazon, Mercado Libre, PeYa, noon, Boots and Droga Raia, among many others, works with every retailer that matters to your business, and has certified Amazon SPN and Mercado Libre experts.")
ES_V2['figs'][1]=("500+","proyectos en 60+ mercados, con equipos propios")
EN_V2['figs'][1]=("500+","projects in 60+ markets, with our own teams")
# v18 · secciones compactas (10/12)
ES_V2['cl_more']="Ver los {n} clientes"
EN_V2['cl_more']="See all {n} clients"
ES_V2.update(ai_tab_data="La IA en las empresas, en datos", more_lbl="Para quién y ejemplo", steps_lbl="Ver los 3 pasos")
EN_V2.update(ai_tab_data="AI in business, by the numbers", more_lbl="Who it's for and example", steps_lbl="See the 3 steps")
ES_V2['ai_vs_lbl']="Lo habitual vs. nuestro enfoque"
EN_V2['ai_vs_lbl']="The usual vs. our approach"
# v19 · accesibilidad (15/12)
ES_V2.update(mq_pause="Pausar la franja animada", privacy_url="/politica-de-privacidad/", access_url="/declaracion-de-accesibilidad/",
  meta_desc="Consultora de Digital Commerce e IA para marcas y retailers de consumo masivo, belleza, farma y mascotas: góndola digital, Amazon, Mercado Libre y retail media.")
EN_V2.update(mq_pause="Pause the scrolling band", privacy_url="/en/privacy-policy/", access_url="/en/accessibility-statement/",
  meta_desc="Digital Commerce and AI consultancy for CPG, Beauty, Pharma and Pet Care brands and retailers: digital shelf, Amazon, Mercado Libre and retail media.")
ES_V2.update(sitemap_url="/mapa-del-sitio/", ft_sitemap="Mapa del sitio")
EN_V2.update(sitemap_url="/en/sitemap/", ft_sitemap="Sitemap")
# v22 · bajada BeOn AI (presentación institucional) y párrafo sin repetición (15/12)
ES_V2.update(ai_tagline="Mejores decisiones comerciales y resultados de negocio medibles, con la IA integrada en la forma de trabajar.",
  ai_p="La IA comercial no falla por la tecnología. Falla por cinco razones previas, y todas son de gestión.")
EN_V2.update(ai_tagline="Enhanced commercial decisions and measurable business results, with AI integrated into the way of working.",
  ai_p="Commercial AI doesn't fail because of technology. It fails for five prior reasons — all of them management.")
# v23 · resultados unificados con las páginas de solución (Matías, 15/12)
_PDP_ES = "10/10 de puntaje de calidad de PDP en Amazon, con mejora en el ranking de ventas, en search y en share of answer en LLMs para marcas de consumo masivo, belleza y cuidado personal a nivel global."
_PDP_EN = "10/10 PDP quality score on Amazon, with improvements in sales rank, search and share of answer in LLMs for CPG, Beauty and Personal Care brands globally."
ES_V2['sols']['econtent']['proof'] = _PDP_ES + " El contenido explica el 53% de la decisión final de compra entre los elementos de la PDP."
EN_V2['sols']['econtent']['proof'] = _PDP_EN + " Content drives 53% of the final purchase decision among PDP elements."
ES_V2['sols']['digital-sales-tracking']['proof'] = "−80% de esfuerzo en procesar sell-out, sell-in, stock y shares de retailers; −50% de esfuerzo para integrar el sell-out de los eTailers, con una vista que vincula la calidad de ejecución en la góndola con las ventas omnicanales."
EN_V2['sols']['digital-sales-tracking']['proof'] = "−80% effort processing retailer sell-out, sell-in, stock and shares; −50% effort integrating eTailer sell-out, with a view linking shelf execution quality to omnichannel sales."
ES_V2['proof'] = [(n, _PDP_ES[6:], s) if n == "10/10" else (n, t, s) for n, t, s in ES_V2['proof']]
EN_V2['proof'] = [(n, _PDP_EN[6:], s) if n == "10/10" else (n, t, s) for n, t, s in EN_V2['proof']]
ES_V2['faq'] = [(q, a.replace("un rediseño reciente llevó una PDP a un puntaje de 10/10 y mejoró su ranking de ventas.", "logramos 10/10 de puntaje de calidad de PDP en Amazon, con mejora en el ranking de ventas, en search y en share of answer en LLMs.")) for q, a in ES_V2['faq']]
EN_V2['faq'] = [(q, a.replace("a recent redesign took a PDP to a 10/10 score with sales rank improvement.", "we reached a 10/10 PDP quality score on Amazon, with improvements in sales rank, search and share of answer in LLMs.")) for q, a in EN_V2['faq']]
ES_V2['proof'] = [(n, "de puntaje de calidad de PDP en Amazon, con mejora en ranking de ventas, search y share of answer en LLMs.", s) if n == "10/10" else (n, t, s) for n, t, s in ES_V2['proof']]
EN_V2['proof'] = [(n, "PDP quality score on Amazon, with gains in sales rank, search and share of answer in LLMs.", s) if n == "10/10" else (n, t, s) for n, t, s in EN_V2['proof']]
# v24 · páginas propias por solución (aprobadas por Matías, 15/12)
_SP = {'strategic-advisory': 'strategic-advisory', 'upskilling': 'upskilling-dcomm-black-belt', 'pes': 'pes-digital-shelf-analytics',
       'econtent': 'econtent-pdp-booster', 'ecatalog': 'ecatalog', 'estore': 'estore-management',
       'retail-media': 'retail-media-hub', 'digital-sales-tracking': 'digital-sales-tracking'}
ES_V2['sol_pages'] = {k: f'/soluciones/{v}/' for k, v in _SP.items()}
EN_V2['sol_pages'] = {k: f'/en/solutions/{v}/' for k, v in _SP.items()}
ES_V2['sol_more'] = "Ver todo sobre {n} →"
EN_V2['sol_more'] = "Everything about {n} →"
