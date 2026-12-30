# -*- coding: utf-8 -*-
# Textos de la web BeOn — EN y ES (LatAm)

CLIENTS = ["Unilever","PepsiCo","Danone","Colgate","Kimberly-Clark","SC Johnson","Clorox","Beiersdorf","Kenvue","Johnson & Johnson",
"Estée Lauder","Burt's Bees","Royal Canin","Eukanuba","Pfizer","Sanofi","GSK","Novo Nordisk","Genomma Lab","Bagó",
"AB InBev","Pernod Ricard","Concha y Toro","Grupo Lala","Walmart","Farmacity","Duracell","Church & Dwight","Softys","NotCo",
"Postobón","GEPP","Agrosuper","Watts","Megalabs","Saval"]

SOL_KEYS = ["s1","s2","s3","s4","s5"]

EN = dict(
lang="en", other_file="beon-es.html", other_lang="es-419", other_lang_name="Español (LatAm)",
lang_switch="<b>EN</b> · ES", lang_aria="Ver en español",
meta_title="BeOn | Digital Commerce Solutions Ecosystem for CPG, Beauty, Pharma & Pet Care",
meta_desc="BeOn is the digital commerce solutions ecosystem that helps CPG, Beauty, Pharma & Pet Care brands grow online sales — strategy, training, eContent, retail media, digital shelf analytics and AI.",
skip="Skip to content",
nav_eco="Ecosystem", nav_sol="Solutions", nav_about="About us", nav_videos="Videos", nav_news="News", nav_contact="Contact",
eco_short="Digital Commerce Ecosystem", ai_short="AI Capabilities", cta_nav="Let's talk",
hero_pill_tag="New", hero_pill="The Digital Commerce Solutions Ecosystem",
hero_h1="We make your brand <span class='grad-lt'>sell more online.</span>",
hero_sub="BeOn is the <strong>digital commerce solutions ecosystem</strong> for <strong>CPG, Beauty, Pharma &amp; Pet Care</strong> brands and retailers. Strategy, people, content, media and data — connected in one partner and powered by AI.",
rot1="Enhancing Digital Sales and AI capabilities for CPG, Beauty, Healthcare and Pet Care.",
rot2="Elevating digital business strategy and execution, globally.",
rot3="Supporting organizations in adopting AI.",
rot4="Promoting data-driven decision-making.",
hero_cta1="Explore the ecosystem", hero_cta2="Watch how it works",
proof1="brands supported", proof2="hubs: AR · CL · MX · ES", proof3="specialists in LatAm & Europe", proof4_n="1", proof4="partner, end-to-end",
marquee_items=["CPG","Beauty","Pharma","Pet Care","·","Digital Commerce Ecosystem","Strategic Advisory","Training & Development","·","eContent PDP Booster","Retail Media Hub","Digital Shelf Analytics","·","AI Commercial Agents","AI Data Readiness","·"],
marquee_hi=["CPG","Digital Commerce Ecosystem","eContent PDP Booster","AI Commercial Agents"],
eco_eyebrow="BeOndComm · Digital Commerce Solutions Ecosystem",
eco_h2="One ecosystem.<br>Every lever of digital growth.",
eco_p="Most brands buy digital commerce in pieces: one agency for content, another for media, a tool for analytics. Our ecosystem connects all five levers so every action feeds the next — and you see the impact on sell-out.",
eco_hub="Five connected solutions. One team. One set of KPIs tied to your sales.",
eco_plan="Plan", eco_build="Build skills", eco_win="Win the PDP", eco_grow="Drive traffic", eco_measure="Measure & fix",
eco_ai="<strong>Powered by BeOnAi.</strong> Every solution in the ecosystem runs faster and smarter with AI — from content generation to automated shelf alerts and commercial agents.",
eco_ai_cta="See AI capabilities",
sol_eyebrow="Digital Sales One-Stop-Shop",
sol_h2="Our solutions, explained",
sol_p="Use them as a complete ecosystem or start with the one that solves your most urgent challenge. Each one is designed to plug into the others.",
lbl_challenge="The challenge", lbl_outcomes="What you get",
s1_t="Strategic Advisory", s1_short="Where to play, how to win, and the roadmap to get there.",
s1_lead="We work side by side with your commercial leadership to diagnose your digital maturity and build a roadmap that turns online into a real growth engine.",
s1_ch="Online is growing, but nobody owns a clear plan for which retailers, which investments and which capabilities come first.",
s1_cards=[("Digital maturity assessment","Benchmark your capabilities against best-in-class peers in your category."),("Channel & retailer strategy","Prioritize marketplaces, retailers, D2C and quick commerce by ROI."),("Operating model design","Roles, processes and ways of working for omnichannel teams."),("KPI & P&L framework","Connect digital execution with sell-out, share and profitability.")],
s1_out=["Prioritized roadmap","Business case","Omnichannel org model"],
s2_t="Training & Development", s2_short="Upskill your teams to lead digital commerce.",
s2_lead="Hands-on programs that give sales, marketing and KAM teams the skills to win in today's digital-first retail.",
s2_ch="Teams are asked to deliver online growth without the know-how to manage retailers, content, media and data.",
s2_cards=[("Digital Commerce Academy","Multi-module curricula tailored to your company and markets."),("Leadership workshops","Strategic sessions for commercial directors and C-level."),("Retailer-specific playbooks","Amazon, Mercado Libre, Walmart, Rappi and more."),("On-the-job coaching","Real-time support embedded in your team's routines.")],
s2_out=["Certified teams","Playbooks","Faster adoption"],
s3_t="eContent PDP Booster", s3_short="Product pages that rank, convince and convert.",
s3_lead="AI-powered creation and optimization of product content — visual assets, SEO/GEO copywriting and syndication — so your products are found and chosen on every digital shelf.",
s3_ch="Incomplete or inconsistent product pages are invisible in search, in AI answers, and lose the sale at the last click.",
s3_cards=[("Visual assets & design","Main images, galleries, infographics and A+ / rich content."),("SEO & GEO copywriting","Titles, bullets and descriptions built for search and AI engines."),("Content syndication","Publish and keep content aligned across all retail partners."),("Content health scoring","Audit and prioritize the PDPs with the highest sales impact.")],
s3_out=["Higher conversion","Better search ranking","Visible in AI answers"],
s4_t="Retail Media Hub", s4_short="Invest in retail media with a plan and proof of ROI.",
s4_lead="We build a sustainable retail media capability using your internal resources and the market's best tools — to maximize return on every dollar.",
s4_ch="Retail media budgets grow every year, but they are spread across retailers with no common strategy, data or way of measuring.",
s4_cards=[("Campaign planning","Media mix with our Share of Visibility tool, by category and keyword."),("Ecosystem & capability assessment","Platforms, touchpoints, contractual model, data and KPIs."),("Capability design","Execution guidelines, where to play & how to win, processes."),("Change management","Pilots, search optimization and upskilling to embed the model.")],
s4_out=["Higher ROAS","Share of Visibility","Retailer-ready plans"],
s5_t="Digital Shelf Analytics & Insights", s5_short="See and fix what's happening on the shelf, daily.",
s5_lead="Perfect eStores, our Revenue Growth Management tool based on online fundamentals, monitors and boosts your execution on the digital shelf to deliver the perfect shopper experience.",
s5_ch="Out-of-stocks, price and promo errors and weak search positions cost sales every day — and nobody sees them in time.",
s5_cards=[("Perfect eStore monitoring","Availability, price, promo, content, ratings and search rank."),("Competitive intelligence","Benchmark your share of shelf and pricing vs. competitors."),("Alerts & workflows","Automatic alerts sent to the right team to act fast."),("Insights & reporting","Executive dashboards with clear recommendations.")],
s5_out=["Fewer lost sales","Price & promo compliance","Actionable insights"],
ai_eyebrow="AI Augmented Capabilities",
ai_h2="AI that works for your commercial team.",
ai_p="We assess, guide and support commercial organizations through their AI adoption journey — together with global technology partners — so AI turns into productivity and growth, not just pilots.",
ai_cta="Talk to an AI specialist",
a1_t="AI Augmented Commercial Organizations", a1_p="We map where AI creates the most value in sales, marketing and KAM, define governance, and drive adoption across teams.",
a1_tags=["Use-case roadmap","Governance","Adoption"],
a2_t="AI Data Readiness", a2_p="AI is only as good as your data. We audit, clean and structure product, sales and retailer data so it can power AI at scale.",
a2_tags=["Data audit","Architecture","Data quality"],
a3_t="AI Commercial Agents", a3_p="We design, build and deploy custom AI agents that automate commercial tasks — from content and pricing checks to reporting.",
a3_tags=["Custom agents","Integration","Continuous optimization"],
st1="Brands supported globally", st2="Markets covered", st3="Years of digital commerce expertise", st4="Focused on your sales & share growth",
cl_eyebrow="Trusted by leading brands", cl_h2="Growing with the world's leading brands and retailers",
cl_p="From global multinationals to regional champions across CPG, Beauty, Pharma, Pet Care and Retail.",
sec_beauty="Beauty & Personal Care", sec_pharma="Pharma & Consumer Health", sec_food="Food & Beverage", sec_home="Home Care",
ab_eyebrow="About us", ab_h2="Multiple experiences.<br>One great team.",
ab_p1="We are a team of <strong>digital commerce, sales and AI specialists</strong> who have led commercial transformations inside the world's largest consumer goods companies.",
ab_p2="That's why we think business first and technology second: we choose the tools that fit your goals, and we stay until the results show up in your sales.",
ab_off="Where we are", ab_off_p="Teams across Latin America and Europe, serving clients globally.",
spain="Spain", cdmx="Mexico City", mexico="Mexico",
why=[("target","Business first, tech second","Experts in commercial strategy and digital commerce. Technology serves your goals — not the other way around."),
("globe","Global reach, local insight","Global best practices with teams that know each market's retailers, shoppers and rules."),
("spark","AI embedded, not bolted on","AI runs through every solution to speed up execution and improve decisions."),
("chart","Data-driven decisions","Every recommendation is grounded in data — from the digital shelf to retail media attribution."),
("bolt","From strategy to execution","We don't just advise: we build, run and optimize alongside your team."),
("star","Category specialists","Born to grow CPG, Beauty, Pharma & Pet Care. Deep category know-how means faster results.")],
pr_eyebrow="How we work", pr_h2="From diagnosis to impact",
p1_t="Assess", p1_p="We audit your digital maturity, data and commercial capabilities, market by market.",
p2_t="Design", p2_p="We co-create the roadmap and pick the ecosystem solutions you need first.",
p3_t="Execute", p3_p="We build and run content, media, analytics, training and AI agents with your team.",
p4_t="Scale", p4_p="We measure the impact on sales and expand what works to new retailers and markets.",
ce_eyebrow="Certifications & memberships",
vi_eyebrow="Videos", vi_h2="See BeOn in action", vi_p="Use cases, demos and perspectives on digital commerce and AI — straight from our team.",
vi_channel="Visit our YouTube channel",
nw_eyebrow="News", nw_h2="Latest from BeOn", nw_p="Updates, use cases, events and insights — automatically synced from our LinkedIn page.",
nw_follow="Follow us on LinkedIn",
news=[("Use cases","How leading brands grow with the ecosystem","Real results from eContent, retail media and digital shelf projects."),("Events","Where to meet the BeOn team","Conferences, webinars and workshops across LatAm and Europe."),("Insights","Digital commerce & AI trends","Our weekly read on what's changing in CPG, Beauty, Pharma and Pet Care.")],
nw_note="This section updates automatically from LinkedIn once the feed connector is enabled.",
cta_h2="Ready to grow?", cta_p="No sales theatre. Just a real conversation about your digital commerce challenges and how to turn them into growth.",
cta_btn="Share your challenge",
co_eyebrow="Contact", co_h2="Tell us your challenge", co_p="Write to us and a specialist will get back to you within 2 business days.",
co_offices="Offices",
f_name="Name", f_company="Company", f_email="Work email", f_country="Country", f_topic="What do you need help with?", f_other="Other",
f_msg="Your challenge", f_consent="I agree that BeOn processes my data to answer this request, as described in the", f_privacy="Privacy Policy", f_send="Send message",
ft_p="Tomorrow's Growth. Today. The digital commerce solutions ecosystem for CPG, Beauty, Pharma & Pet Care brands.",
ft_company="Company", ft_privacy="Privacy Policy", ft_access="Accessibility", ft_cookies="Cookie settings",
privacy_body="<p><em>[Paste here the current Privacy Policy text from beonglobal.co. The summary below is a placeholder structure.]</em></p><h3>Data controller</h3><p>BeOn — hello@beon.la</p><h3>What data we collect</h3><p>Data you send through the contact form (name, company, email, country, message) and, only if you accept, analytics cookies.</p><h3>Purpose</h3><p>To answer your request and improve this website.</p><h3>Your rights</h3><p>You can access, rectify or delete your data by writing to hello@beon.la.</p>",
access_body="<p><em>[Paste here the current Accessibility statement from beonglobal.co.]</em></p><p>This website is designed to follow WCAG 2.1 AA: keyboard navigation, sufficient contrast, text alternatives for images and support for reduced motion. If you find any barrier, please write to hello@beon.la.</p>",
ck_p="We use necessary cookies to make this site work and, with your consent, analytics cookies (Google Analytics) to improve it.",
ck_all="Accept all", ck_nec="Necessary only",
js=dict(play="Play video", formInvalid="Please complete the required fields and accept the privacy policy.", formOk="Thanks! We'll get back to you within 2 business days.", formErr="Something went wrong. Please write to hello@beon.la.", formMail="Your email app has opened with the message ready to send."),
videos=[dict(type="youtube",id="kPlwRagiYdE",title="eContent PDP Booster: visual assets, SEO/GEO copywriting & syndication",meta="eContent · BeOn",desc="How we create and syndicate product content that ranks and converts."),
dict(type="youtube",id="3j4n-Jc2F2E",title="Perfect eStores use case: track & correct pricing and promo",meta="Digital Shelf Analytics · BeOn",desc="Perfect eStores in action: detect and fix price and promo issues across retailers.")],
)

ES = dict(
lang="es-419", other_file="beon-en.html", other_lang="en", other_lang_name="English",
lang_switch="EN · <b>ES</b>", lang_aria="View in English",
meta_title="BeOn | Ecosistema de soluciones de Digital Commerce para consumo masivo, belleza, farma y mascotas",
meta_desc="BeOn es el ecosistema de soluciones de digital commerce que ayuda a marcas de consumo masivo, belleza, farma y mascotas a crecer en ventas online: estrategia, capacitación, eContent, retail media, analítica de góndola digital e IA.",
skip="Ir al contenido",
nav_eco="Ecosistema", nav_sol="Soluciones", nav_about="Nosotros", nav_videos="Videos", nav_news="Novedades", nav_contact="Contacto",
eco_short="Ecosistema de Digital Commerce", ai_short="Capacidades de IA", cta_nav="Hablemos",
hero_pill_tag="Nuevo", hero_pill="El ecosistema de soluciones de Digital Commerce",
hero_h1="Hacemos que tu marca <span class='grad-lt'>venda más online.</span>",
hero_sub="BeOn es el <strong>ecosistema de soluciones de digital commerce</strong> para marcas y retailers de <strong>consumo masivo, belleza, farma y mascotas</strong>. Estrategia, equipos, contenido, medios y datos, conectados en un solo partner e impulsados por IA.",
rot1="Potenciamos las ventas digitales y la IA en consumo masivo, belleza, salud y mascotas.",
rot2="Elevamos la estrategia y la ejecución del negocio digital, a nivel global.",
rot3="Acompañamos a las organizaciones en la adopción de IA.",
rot4="Impulsamos decisiones basadas en datos.",
hero_cta1="Conocé el ecosistema", hero_cta2="Mirá cómo funciona",
proof1="marcas acompañadas", proof2="hubs: AR · CL · MX · ES", proof3="especialistas en LatAm y Europa", proof4_n="1", proof4="partner, de punta a punta",
marquee_items=["Consumo masivo","Belleza","Farma","Mascotas","·","Ecosistema de Digital Commerce","Asesoría estratégica","Capacitación y desarrollo","·","eContent PDP Booster","Retail Media Hub","Analítica de góndola digital","·","Agentes comerciales con IA","Datos listos para IA","·"],
marquee_hi=["Consumo masivo","Ecosistema de Digital Commerce","eContent PDP Booster","Agentes comerciales con IA"],
eco_eyebrow="BeOndComm · Ecosistema de soluciones de Digital Commerce",
eco_h2="Un ecosistema.<br>Todas las palancas del crecimiento digital.",
eco_p="La mayoría de las marcas compra digital commerce por partes: una agencia para contenido, otra para medios, una herramienta para analítica. Nuestro ecosistema conecta las cinco palancas para que cada acción potencie a la siguiente, y para que veas el impacto en el sell-out.",
eco_hub="Cinco soluciones conectadas. Un solo equipo. KPIs atados a tus ventas.",
eco_plan="Planificar", eco_build="Capacitar", eco_win="Ganar la PDP", eco_grow="Generar tráfico", eco_measure="Medir y corregir",
eco_ai="<strong>Impulsado por BeOnAi.</strong> Cada solución del ecosistema funciona más rápido y mejor con IA: desde la generación de contenido hasta alertas automáticas de góndola y agentes comerciales.",
eco_ai_cta="Ver capacidades de IA",
sol_eyebrow="Digital Sales One-Stop-Shop",
sol_h2="Nuestras soluciones, en detalle",
sol_p="Usalas como ecosistema completo o empezá por la que resuelve tu desafío más urgente. Cada una está pensada para conectarse con las demás.",
lbl_challenge="El desafío", lbl_outcomes="Lo que obtenés",
s1_t="Asesoría estratégica", s1_short="Dónde jugar, cómo ganar y la hoja de ruta para lograrlo.",
s1_lead="Trabajamos junto a tu liderazgo comercial para diagnosticar tu madurez digital y construir una hoja de ruta que convierta al canal online en un verdadero motor de crecimiento.",
s1_ch="El online crece, pero nadie tiene un plan claro sobre qué retailers, qué inversiones y qué capacidades priorizar.",
s1_cards=[("Diagnóstico de madurez digital","Compará tus capacidades con los mejores de tu categoría."),("Estrategia de canales y retailers","Priorizá marketplaces, retailers, D2C y quick commerce según ROI."),("Diseño del modelo operativo","Roles, procesos y formas de trabajo para equipos omnicanal."),("Marco de KPIs y P&L","Conectá la ejecución digital con sell-out, share y rentabilidad.")],
s1_out=["Hoja de ruta priorizada","Business case","Modelo organizacional omnicanal"],
s2_t="Capacitación y desarrollo", s2_short="Formamos a tus equipos para liderar el digital commerce.",
s2_lead="Programas prácticos que les dan a los equipos de ventas, marketing y KAM las habilidades para ganar en el retail digital de hoy.",
s2_ch="A los equipos se les pide crecimiento online sin el conocimiento para gestionar retailers, contenido, medios y datos.",
s2_cards=[("Academia de Digital Commerce","Programas de varios módulos adaptados a tu empresa y mercados."),("Talleres para líderes","Sesiones estratégicas para directores comerciales y C-level."),("Playbooks por retailer","Amazon, Mercado Libre, Walmart, Rappi y más."),("Coaching en el puesto","Acompañamiento en tiempo real dentro de la rutina del equipo.")],
s2_out=["Equipos certificados","Playbooks","Adopción más rápida"],
s3_t="eContent PDP Booster", s3_short="Fichas de producto que posicionan, convencen y convierten.",
s3_lead="Creación y optimización de contenido de producto con IA (assets visuales, redacción SEO/GEO y sindicación) para que tus productos sean encontrados y elegidos en cada góndola digital.",
s3_ch="Las fichas incompletas o inconsistentes no aparecen en las búsquedas ni en las respuestas de la IA, y pierden la venta en el último clic.",
s3_cards=[("Assets visuales y diseño","Imagen principal, galerías, infografías y contenido A+ / enriquecido."),("Redacción SEO y GEO","Títulos, bullets y descripciones pensados para buscadores y motores de IA."),("Sindicación de contenido","Publicá y mantené el contenido alineado en todos los retailers."),("Scoring de salud del contenido","Auditamos y priorizamos las PDP con mayor impacto en ventas.")],
s3_out=["Más conversión","Mejor posicionamiento","Visibilidad en respuestas de IA"],
s4_t="Retail Media Hub", s4_short="Invertí en retail media con un plan y ROI comprobable.",
s4_lead="Construimos una capacidad de retail media sostenible, combinando tus recursos internos con las mejores herramientas del mercado, para maximizar el retorno de cada peso invertido.",
s4_ch="Los presupuestos de retail media crecen cada año, pero se reparten entre retailers sin una estrategia, datos ni forma de medir comunes.",
s4_cards=[("Planificación de campañas","Mix de medios con nuestra herramienta Share of Visibility, por categoría y keyword."),("Evaluación del ecosistema y capacidades","Plataformas, puntos de contacto, modelo contractual, datos y KPIs."),("Diseño de capacidades","Guías de ejecución, dónde jugar y cómo ganar, procesos."),("Gestión del cambio","Pilotos, optimización de búsqueda y capacitación para instalar el modelo.")],
s4_out=["Mayor ROAS","Share of Visibility","Planes por retailer"],
s5_t="Analítica e insights de góndola digital", s5_short="Mirá y corregí lo que pasa en la góndola, todos los días.",
s5_lead="Perfect eStores, nuestra herramienta de Revenue Growth Management basada en los fundamentos online, monitorea y potencia tu ejecución en la góndola digital para lograr la experiencia de compra perfecta.",
s5_ch="Los quiebres de stock, los errores de precio y promoción y las malas posiciones en búsqueda cuestan ventas todos los días, y nadie los ve a tiempo.",
s5_cards=[("Monitoreo Perfect eStore","Disponibilidad, precio, promo, contenido, ratings y posición en búsqueda."),("Inteligencia competitiva","Compará tu share de góndola y tus precios con la competencia."),("Alertas y flujos de trabajo","Alertas automáticas al equipo correcto para actuar rápido."),("Insights y reportes","Tableros ejecutivos con recomendaciones claras.")],
s5_out=["Menos ventas perdidas","Cumplimiento de precio y promo","Insights accionables"],
ai_eyebrow="AI Augmented Capabilities",
ai_h2="IA que trabaja para tu equipo comercial.",
ai_p="Evaluamos, guiamos y acompañamos a las organizaciones comerciales en su camino de adopción de IA, junto a partners tecnológicos globales, para que la IA se traduzca en productividad y crecimiento, no solo en pilotos.",
ai_cta="Hablá con un especialista en IA",
a1_t="Organizaciones comerciales aumentadas con IA", a1_p="Identificamos dónde la IA genera más valor en ventas, marketing y KAM, definimos la gobernanza e impulsamos la adopción en los equipos.",
a1_tags=["Hoja de ruta de casos de uso","Gobernanza","Adopción"],
a2_t="Datos listos para IA", a2_p="La IA es tan buena como tus datos. Auditamos, limpiamos y estructuramos datos de producto, ventas y retailers para que impulsen la IA a escala.",
a2_tags=["Auditoría de datos","Arquitectura","Calidad de datos"],
a3_t="Agentes comerciales con IA", a3_p="Diseñamos, construimos e implementamos agentes de IA a medida que automatizan tareas comerciales, desde contenido y control de precios hasta reportes.",
a3_tags=["Agentes a medida","Integración","Optimización continua"],
st1="Marcas acompañadas en el mundo", st2="Mercados cubiertos", st3="Años de experiencia en digital commerce", st4="Enfocados en tus ventas y share",
cl_eyebrow="Confían en nosotros", cl_h2="Crecemos junto a las marcas y retailers líderes",
cl_p="Desde multinacionales globales hasta campeones regionales en consumo masivo, belleza, farma, mascotas y retail.",
sec_beauty="Belleza y cuidado personal", sec_pharma="Farma y consumer health", sec_food="Alimentos y bebidas", sec_home="Cuidado del hogar",
ab_eyebrow="Nosotros", ab_h2="Múltiples experiencias.<br>Un gran equipo.",
ab_p1="Somos un equipo de <strong>especialistas en digital commerce, ventas e IA</strong> que lideró transformaciones comerciales dentro de las mayores compañías de consumo del mundo.",
ab_p2="Por eso pensamos primero en el negocio y después en la tecnología: elegimos las herramientas que se ajustan a tus objetivos y nos quedamos hasta que los resultados se ven en tus ventas.",
ab_off="Dónde estamos", ab_off_p="Equipos en Latinoamérica y Europa, con clientes en todo el mundo.",
spain="España", cdmx="Ciudad de México", mexico="México",
why=[("target","Primero el negocio, después la tecnología","Expertos en estrategia comercial y digital commerce. La tecnología está al servicio de tus objetivos, no al revés."),
("globe","Alcance global, conocimiento local","Mejores prácticas globales con equipos que conocen los retailers, shoppers y reglas de cada mercado."),
("spark","IA integrada, no agregada","La IA atraviesa cada solución para acelerar la ejecución y mejorar las decisiones."),
("chart","Decisiones basadas en datos","Cada recomendación se apoya en datos, desde la góndola digital hasta la atribución de retail media."),
("bolt","De la estrategia a la ejecución","No solo asesoramos: construimos, operamos y optimizamos junto a tu equipo."),
("star","Especialistas en categoría","Nacimos para hacer crecer consumo masivo, belleza, farma y mascotas. Conocer la categoría acelera los resultados.")],
pr_eyebrow="Cómo trabajamos", pr_h2="Del diagnóstico al impacto",
p1_t="Diagnosticar", p1_p="Auditamos tu madurez digital, tus datos y tus capacidades comerciales, mercado por mercado.",
p2_t="Diseñar", p2_p="Co-creamos la hoja de ruta y elegimos las soluciones del ecosistema que necesitás primero.",
p3_t="Ejecutar", p3_p="Construimos y operamos contenido, medios, analítica, capacitación y agentes de IA con tu equipo.",
p4_t="Escalar", p4_p="Medimos el impacto en ventas y llevamos lo que funciona a nuevos retailers y mercados.",
ce_eyebrow="Certificaciones y membresías",
vi_eyebrow="Videos", vi_h2="BeOn en acción", vi_p="Casos de uso, demos y miradas sobre digital commerce e IA, directo de nuestro equipo.",
vi_channel="Visitá nuestro canal de YouTube",
nw_eyebrow="Novedades", nw_h2="Lo último de BeOn", nw_p="Novedades, casos, eventos e insights, sincronizados automáticamente desde nuestra página de LinkedIn.",
nw_follow="Seguinos en LinkedIn",
news=[("Casos de uso","Cómo crecen las marcas líderes con el ecosistema","Resultados reales de proyectos de eContent, retail media y góndola digital."),("Eventos","Dónde encontrar al equipo de BeOn","Congresos, webinars y talleres en Latinoamérica y Europa."),("Insights","Tendencias de digital commerce e IA","Nuestra lectura semanal de lo que cambia en consumo masivo, belleza, farma y mascotas.")],
nw_note="Esta sección se actualiza automáticamente desde LinkedIn una vez activado el conector del feed.",
cta_h2="¿Listo para crecer?", cta_p="Sin vueltas comerciales. Una conversación real sobre tus desafíos de digital commerce y cómo convertirlos en crecimiento.",
cta_btn="Contanos tu desafío",
co_eyebrow="Contacto", co_h2="Contanos tu desafío", co_p="Escribinos y un especialista te responde dentro de los 2 días hábiles.",
co_offices="Oficinas",
f_name="Nombre", f_company="Empresa", f_email="Email corporativo", f_country="País", f_topic="¿En qué te podemos ayudar?", f_other="Otro",
f_msg="Tu desafío", f_consent="Acepto que BeOn trate mis datos para responder esta consulta, según la", f_privacy="Política de privacidad", f_send="Enviar mensaje",
ft_p="Tomorrow's Growth. Today. El ecosistema de soluciones de digital commerce para marcas de consumo masivo, belleza, farma y mascotas.",
ft_company="Compañía", ft_privacy="Política de privacidad", ft_access="Accesibilidad", ft_cookies="Configurar cookies",
privacy_body="<p><em>[Pegar aquí el texto vigente de la Política de privacidad de beonglobal.co. Lo de abajo es una estructura de referencia.]</em></p><h3>Responsable del tratamiento</h3><p>BeOn — hello@beon.la</p><h3>Qué datos recopilamos</h3><p>Los datos que envías por el formulario de contacto (nombre, empresa, email, país, mensaje) y, solo si los aceptás, cookies de analítica.</p><h3>Finalidad</h3><p>Responder tu consulta y mejorar este sitio.</p><h3>Tus derechos</h3><p>Podés acceder, rectificar o eliminar tus datos escribiendo a hello@beon.la.</p>",
access_body="<p><em>[Pegar aquí la Declaración de accesibilidad vigente de beonglobal.co.]</em></p><p>Este sitio está diseñado siguiendo WCAG 2.1 AA: navegación con teclado, contraste suficiente, textos alternativos en imágenes y soporte para movimiento reducido. Si encontrás alguna barrera, escribinos a hello@beon.la.</p>",
ck_p="Usamos cookies necesarias para que el sitio funcione y, con tu consentimiento, cookies de analítica (Google Analytics) para mejorarlo.",
ck_all="Aceptar todas", ck_nec="Solo necesarias",
js=dict(play="Reproducir video", formInvalid="Completá los campos obligatorios y aceptá la política de privacidad.", formOk="¡Gracias! Te respondemos dentro de los 2 días hábiles.", formErr="Algo salió mal. Escribinos a hello@beon.la.", formMail="Se abrió tu app de correo con el mensaje listo para enviar."),
videos=[dict(type="youtube",id="kPlwRagiYdE",title="eContent PDP Booster: assets visuales, redacción SEO/GEO y sindicación",meta="eContent · BeOn",desc="Cómo creamos y sindicamos contenido de producto que posiciona y convierte."),
dict(type="youtube",id="3j4n-Jc2F2E",title="Caso Perfect eStores: control y corrección de precios y promociones",meta="Analítica de góndola digital · BeOn",desc="Perfect eStores en acción: detectar y corregir problemas de precio y promo en cada retailer.")],
)

# ───────── Ronda 2 de cambios (27/11/2026) ─────────
VID = lambda t1,t2,t3,t4,m1,m2,m3,m4,d1,d2,d3,d4: [
 dict(type="youtube",id="kPlwRagiYdE",title=t1,meta=m1,desc=d1),
 dict(type="youtube",id="mIlRdqS1j7g",title=t2,meta=m2,desc=d2),
 dict(type="youtube",id="F_t80Jgxw5M",title=t3,meta=m3,desc=d3),
 dict(type="youtube",id="Kj683V6_JQA",title=t4,meta=m4,desc=d4)]

ES.update(
meta_title="BeOn | Ecosistema de soluciones de Digital Commerce e IA para consumo masivo, belleza, farma y mascotas",
hero_h1="Traemos crecimiento a <span class='grad-lt'>CPG, Belleza, Farma y Cuidado de Mascotas</span>, a través de Capacidades Comerciales preparadas para el Futuro.",
hero_sub="Tu negocio, diseñado para <strong>Crecer Ahora</strong> y preparado para las <strong>oportunidades del Mañana</strong>. Somos el <strong>ecosistema de soluciones de digital commerce</strong>, impulsado por IA, y acompañamos a tus equipos comerciales a adoptarla.",
proof1="marcas acompañadas", proof4="partner, de punta a punta",
eco_eyebrow="BeOn dComm · Ecosistema de soluciones de Digital Commerce",
eco_p="La mayoría de las marcas compra digital commerce por partes: una agencia para contenido, otra para medios, una herramienta para analítica. Nuestro ecosistema conecta todas las palancas para que cada acción potencie a la siguiente, y para que veas el impacto en el sell-out.",
eco_hub="Todas nuestras soluciones, conectadas. Un solo equipo. KPIs atados a tus ventas.",
eco_ai="<strong>Todo, impulsado por IA.</strong> Usamos IA en cada solución del ecosistema, desde la generación de contenido hasta alertas automáticas de góndola. Y además <strong>ayudamos a tus equipos comerciales a adoptarla y sacarle el máximo provecho</strong>.",
eco_ai_cta="Cómo acompañamos la adopción de IA",
sol_p="Usalas como ecosistema completo o empezá por la que resuelve tu desafío más urgente. Todas nuestras soluciones están pensadas para conectarse entre sí.",
s2_lead="Programas prácticos que permiten democratizar el Digital Commerce y les dan a los equipos de ventas, marketing y otras funciones clave las habilidades para ganar en el retail digital de hoy.",
s2_cards=[("dComm Black Belt Program","Programa de formación de varios módulos adaptado a tu empresa y mercados."),("Talleres para líderes","Sesiones estratégicas para directores comerciales y C-level."),("Playbooks por Canal y Retailer","Amazon, Mercado Libre, Walmart, Rappi, quick commerce y más."),("Coaching en el puesto","Acompañamiento en tiempo real dentro de la rutina del equipo.")],
s3_lead="Creación y optimización de contenido de producto para que tu marca sea encontrada y elegida en retailers, LLMs y agentes de IA (assets visuales, redacción SEO/GEO y sindicación).",
s5_t="PeS: Analítica e insights de góndola digital e IA",
s5_short="Mirá y corregí lo que pasa en la góndola digital y agentic, todos los días.",
s5_lead="Perfect eStores, nuestra herramienta de Revenue Growth Management basada en los fundamentos online, monitorea y potencia tu ejecución en la góndola digital y la IA para lograr la experiencia de compra perfecta.",
s5_cards=[("Monitoreo Perfect eStore","Todos los básicos como disponibilidad, precio, promo, contenido, ratings y posición en search, además de métricas sobre la visibilidad de tu marca en retailers y agentes de IA."),("Inteligencia competitiva","Compará tu share de góndola y tus precios con la competencia."),("Alertas y flujos de trabajo","Alertas automáticas al equipo correcto para actuar rápido."),("Insights y reportes","Tableros ejecutivos con recomendaciones claras.")],
s5_out=["Menos ventas perdidas","Visibilidad en agentes de IA","Insights accionables"],
ai_short="AI Augmented Commerce",
ai_eyebrow="BeOn AI · AI Augmented Commerce",
ai_h2="IA que se ve en tu P&L.", ai_h2_plain="IA que se ve en tu P&L",
ai_p="Rediseñamos los procesos comerciales con las capacidades de la IA para lograr mejores decisiones, más agilidad y mejores resultados de negocio.",
ai_p2="No entregamos una herramienta: diseñamos una nueva forma de gestionar el negocio y acompañamos su adopción hasta que produce resultados tangibles. Y lo medimos en calidad de decisiones comerciales y su impacto en el P&L, no en cantidad de casos desplegados.",
ai_vs=[("Pilotos aislados que no escalan","Procesos de decisión rediseñados, que la organización usa"),("Medir modelos desplegados y horas ahorradas","Medir decisiones comerciales y su impacto en el P&L"),("Un proveedor que implementa y se va","Un proceso que se sostiene y mejora en el tiempo")],
ai_offer_t="Diagnóstico de Oportunidad Comercial con IA",
ai_offer_p="Sin costo y sin compromiso: en cinco semanas, una propuesta concreta sobre el proceso que más impacto puede tener en tu P&L.",
ai_cta="Pedí tu diagnóstico",
lbl_what="Qué aporta",
ai_areas=[("Selección de casos de uso","Use Case Identification & Prioritization","Identificamos dónde la IA puede mejorar decisiones comerciales y priorizamos por impacto en el P&L y factibilidad.","La inversión va al proceso que más impacta en el negocio, no al caso más vistoso."),
("Datos listos para decidir","Data Readiness","Integramos y normalizamos las fuentes comerciales, con una sola definición por métrica.","Una única fuente de verdad en la que todos confían, y sobre la que la IA puede operar con confianza."),
("Rediseño del proceso de decisión","Workflow Redesign","Rediseñamos quién decide, con qué información, cuándo y con qué reglas, con la IA integrada al proceso.","Rediseñar el proceso es lo que más se asocia al impacto de la IA en el EBIT."),
("Selección y orquestación de soluciones","Solution Selection & Orchestration","Elegimos qué construir, comprar o aprovechar, y lideramos su integración e implementación, incluso a medida.","La mejor solución, sin sesgo y funcionando en la operación: somos agnósticos respecto de la tecnología."),
("Adopción y gestión del cambio","Change Management","Contrapartes desde el día uno, capacitación por rol, rituales de gestión e incentivos alineados a la nueva forma de decidir.","El equipo usa la solución, el negocio captura el beneficio y el resultado se sostiene.")],
ab_off_p="Equipos y clientes globales.",
why=[w if w[0]!="spark" else ("spark","IA integrada y adoptada","La IA atraviesa cada solución, y acompañamos a los equipos comerciales a adoptarla y sacarle el máximo provecho.") for w in ES["why"]],
vi_p="Demos y casos de uso de digital commerce e IA, directo de nuestro canal de YouTube.",
videos=VID("eContent PDP Booster: assets visuales, redacción SEO/GEO y sindicación","PeS · Perfect eStores: analítica de góndola digital e IA","Casos de uso eContent","Casos de uso IA: roleplaying comercial",
 "eContent · BeOn","PeS · BeOn","Casos de uso · BeOn","BeOn AI",
 "Cómo creamos y sindicamos contenido de producto que posiciona y convierte.","Perfect eStores en acción.","Resultados reales de proyectos de eContent.","Cómo usamos IA para entrenar equipos comerciales con roleplaying."),
nw_eyebrow="News y casos de uso", nw_h2="Lo último de BeOn", nw_p="Novedades y casos de uso, publicados en nuestra página de LinkedIn.",
nw_follow="Seguinos en LinkedIn",
news_one=("News y casos de uso","Novedades, proyectos y resultados de BeOn, actualizados en LinkedIn.","Ver en LinkedIn"),
co_p="Escribinos y un especialista te responde para escuchar y proponerte una solución.",
ft_p="Tomorrow's Growth. Today. Capacidades comerciales preparadas para el futuro para CPG, belleza, farma y mascotas.",
)

EN.update(
meta_title="BeOn | Digital Commerce & AI Solutions Ecosystem for CPG, Beauty, Pharma & Pet Care",
hero_h1="We bring growth to <span class='grad-lt'>CPG, Beauty, Pharma &amp; Pet Care</span> through Future-Ready Commerce Capabilities.",
hero_sub="Your business, built to <strong>Grow Now</strong> and prepared for the <strong>opportunities of Tomorrow</strong>. We are the <strong>digital commerce solutions ecosystem</strong>, powered by AI — and we help your commercial teams adopt it.",
proof1="brands supported", proof4="partner, end-to-end",
eco_eyebrow="BeOn dComm · Digital Commerce Solutions Ecosystem",
eco_p="Most brands buy digital commerce in pieces: one agency for content, another for media, a tool for analytics. Our ecosystem connects every lever so each action feeds the next — and you see the impact on sell-out.",
eco_hub="All our solutions, connected. One team. KPIs tied to your sales.",
eco_ai="<strong>Everything, powered by AI.</strong> We use AI across every solution in the ecosystem, from content generation to automated shelf alerts. And we <strong>help your commercial teams adopt it and get the most out of it</strong>.",
eco_ai_cta="How we drive AI adoption",
sol_p="Use them as a complete ecosystem or start with the one that solves your most urgent challenge. All our solutions are designed to connect with each other.",
s2_lead="Hands-on programs that democratize Digital Commerce and give sales, marketing and other key functions the skills to win in today's digital retail.",
s2_cards=[("dComm Black Belt Program","Multi-module program tailored to your company and markets."),("Leadership workshops","Strategic sessions for commercial directors and C-level."),("Channel & Retailer Playbooks","Amazon, Mercado Libre, Walmart, Rappi, quick commerce and more."),("On-the-job coaching","Real-time support embedded in your team's routines.")],
s3_lead="Product content creation and optimization so your brand is found and chosen across retailers, LLMs and AI agents (visual assets, SEO/GEO copywriting and syndication).",
s5_t="PeS: Digital Shelf & AI Analytics and Insights",
s5_short="See and fix what happens on the digital and agentic shelf, every day.",
s5_lead="Perfect eStores, our Revenue Growth Management tool based on online fundamentals, monitors and boosts your execution on the digital shelf and in AI to deliver the perfect shopper experience.",
s5_cards=[("Perfect eStore monitoring","All the basics — availability, price, promo, content, ratings and search rank — plus metrics on your brand's visibility across retailers and AI agents."),("Competitive intelligence","Benchmark your share of shelf and pricing vs. competitors."),("Alerts & workflows","Automatic alerts sent to the right team to act fast."),("Insights & reporting","Executive dashboards with clear recommendations.")],
s5_out=["Fewer lost sales","Visibility in AI agents","Actionable insights"],
ai_short="AI Augmented Commerce",
ai_eyebrow="BeOn AI · AI Augmented Commerce",
ai_h2="AI that shows in your P&L.", ai_h2_plain="AI that shows in your P&L",
ai_p="We redesign commercial processes with AI capabilities to deliver better decisions, more agility and better business results.",
ai_p2="We don't deliver a tool: we design a new way of managing the business and support its adoption until it produces tangible results. And we measure it by the quality of commercial decisions and their P&L impact — not by the number of use cases deployed.",
ai_vs=[("Isolated pilots that don't scale","Redesigned decision processes the organization actually uses"),("Measuring models deployed and hours saved","Measuring commercial decisions and their P&L impact"),("A vendor that implements and leaves","A process that is sustained and improves over time")],
ai_offer_t="AI Commercial Opportunity Diagnostic",
ai_offer_p="Free and with no commitment: in five weeks, a concrete proposal for the process with the highest potential impact on your P&L.",
ai_cta="Request your diagnostic",
lbl_what="What it delivers",
ai_areas=[("Use case selection","Use Case Identification & Prioritization","We identify where AI can improve commercial decisions and prioritize by P&L impact and feasibility.","Investment goes to the process that moves the business most, not the flashiest case."),
("Decision-ready data","Data Readiness","We integrate and normalize commercial data sources, with a single definition per metric.","One source of truth everyone trusts — and AI can operate on with confidence."),
("Decision process redesign","Workflow Redesign","We redesign who decides, with what information, when and under which rules, with AI built into the process.","Process redesign is the factor most associated with AI's impact on EBIT."),
("Solution selection & orchestration","Solution Selection & Orchestration","We decide what to build, buy or leverage, and lead integration and implementation — custom when needed.","The best solution, unbiased and working in operations: we are technology-agnostic."),
("Adoption & change management","Change Management","Named counterparts from day one, role-based training, management rituals and incentives aligned to the new way of deciding.","The team uses the solution, the business captures the benefit and results last.")],
ab_off_p="Global teams and clients.",
why=[w if w[0]!="spark" else ("spark","AI embedded and adopted","AI runs through every solution — and we help commercial teams adopt it and get the most out of it.") for w in EN["why"]],
vi_p="Demos and use cases on digital commerce and AI, straight from our YouTube channel.",
videos=VID("eContent PDP Booster: visual assets, SEO/GEO copywriting & syndication","PeS · Perfect eStores: digital shelf & AI analytics","eContent use cases","AI use cases: commercial roleplaying",
 "eContent · BeOn","PeS · BeOn","Use cases · BeOn","BeOn AI",
 "How we create and syndicate product content that ranks and converts.","Perfect eStores in action.","Real results from eContent projects.","How we use AI to train commercial teams through roleplaying."),
nw_eyebrow="News & use cases", nw_h2="Latest from BeOn", nw_p="News and use cases, published on our LinkedIn page.",
news_one=("News & use cases","BeOn news, projects and results — updated on LinkedIn.","View on LinkedIn"),
co_p="Write to us and a specialist will get back to you to listen and propose a solution.",
ft_p="Tomorrow's Growth. Today. Future-ready commerce capabilities for CPG, Beauty, Pharma & Pet Care.",
)
ES["chips"]=["Asesoría estratégica","Capacitación","eContent","Retail Media","PeS · Góndola digital e IA"]
EN["chips"]=["Strategic Advisory","Training","eContent","Retail Media","PeS · Digital shelf & AI"]

# ───────── Ronda 3 (27/11/2026): paso 5 con PeS + Digital Sales Tracking · español neutro profesional (MX/CL), tuteo ─────────
ES.update(
hero_cta1="Conoce el ecosistema", hero_cta2="Mira cómo funciona",
hero_sub="Tu negocio, diseñado para <strong>Crecer Ahora</strong> y preparado para las <strong>oportunidades del Mañana</strong>. Somos el <strong>ecosistema de soluciones de digital commerce</strong>, impulsado por IA, y acompañamos a tus equipos comerciales en su adopción.",
rot1="Potenciamos las ventas digitales y las capacidades de IA en consumo masivo, belleza, salud y mascotas.",
eco_p="La mayoría de las compañías contrata digital commerce por partes: una agencia para contenido, otra para medios y una herramienta para analítica. Nuestro ecosistema conecta todas las palancas para que cada acción potencie a la siguiente y el impacto se refleje en el sell-out.",
eco_hub="Todas nuestras soluciones, conectadas. Un solo equipo. KPIs ligados a tus ventas.",
eco_ai="<strong>Todo, impulsado por IA.</strong> Integramos IA en cada solución del ecosistema, desde la generación de contenido hasta las alertas automáticas de góndola digital. Además, <strong>acompañamos a tus equipos comerciales para que la adopten y obtengan el máximo valor</strong>.",
sol_p="Puedes implementarlas como un ecosistema integral o comenzar por la que resuelve tu prioridad más urgente. Todas nuestras soluciones están diseñadas para conectarse entre sí.",
lbl_challenge="El reto", lbl_outcomes="Resultados",
s1_short="Dónde competir, cómo ganar y la hoja de ruta para lograrlo.",
s1_lead="Trabajamos junto a la dirección comercial para diagnosticar la madurez digital de tu organización y construir una hoja de ruta que convierta el canal online en un verdadero motor de crecimiento.",
s1_ch="El canal online crece, pero no existe un plan claro sobre qué retailers, qué inversiones y qué capacidades priorizar.",
s1_cards=[("Diagnóstico de madurez digital","Comparamos tus capacidades con las mejores prácticas de tu categoría."),("Estrategia de canales y retailers","Priorizamos marketplaces, retailers, D2C y quick commerce según su retorno."),("Diseño del modelo operativo","Roles, procesos y formas de trabajo para equipos omnicanal."),("Marco de KPIs y P&L","Vinculamos la ejecución digital con el sell-out, el market share y la rentabilidad.")],
s2_short="Formamos a tus equipos para liderar el digital commerce.",
s2_ch="Se pide a los equipos crecer en el canal online sin contar con el conocimiento para gestionar retailers, contenido, medios y datos.",
s2_cards=[("dComm Black Belt Program","Programa de formación modular, adaptado a tu compañía y a tus mercados."),("Talleres para líderes","Sesiones estratégicas para directores comerciales y C-level."),("Playbooks por Canal y Retailer","Amazon, Mercado Libre, Walmart, Rappi, quick commerce y más."),("Coaching en el puesto de trabajo","Acompañamiento en tiempo real, integrado a la rutina del equipo.")],
s3_short="Fichas de producto que posicionan, convencen y convierten.",
s3_ch="Las fichas incompletas o inconsistentes no aparecen en las búsquedas ni en las respuestas de la IA, y pierden la venta en el último clic.",
s3_cards=[("Assets visuales y diseño","Imagen principal, galerías, infografías y contenido A+ o enriquecido."),("Redacción SEO y GEO","Títulos, bullets y descripciones optimizados para buscadores y motores de IA."),("Sindicación de contenido","Publicamos y mantenemos el contenido alineado en todos los retailers."),("Scoring de salud del contenido","Auditamos y priorizamos las fichas con mayor impacto en ventas.")],
s4_short="Inversión en retail media con un plan y un retorno medible.",
s4_lead="Construimos una capacidad de retail media sostenible, combinando tus recursos internos con las mejores herramientas del mercado para maximizar el retorno de cada inversión.",
s4_ch="Los presupuestos de retail media crecen cada año, pero se distribuyen entre retailers sin una estrategia, datos ni métricas comunes.",
s4_cards=[("Planeación de campañas","Mix de medios con nuestra herramienta Share of Visibility, por categoría y palabra clave."),("Evaluación del ecosistema y capacidades","Plataformas, puntos de contacto, modelo contractual, datos y KPIs."),("Diseño de capacidades","Lineamientos de ejecución, dónde competir y cómo ganar, procesos."),("Gestión del cambio","Pilotos, optimización de búsqueda y capacitación para consolidar el modelo.")],
s5_t="PeS y Digital Sales Tracking",
s5_short="Mide y corrige todo lo que pasa en la góndola digital y en chats de IA, todos los días. Analiza cómo evolucionan tus ventas y toma las mejores decisiones de negocio.",
s5_lead="Dos herramientas que trabajan juntas. <strong>PeS · Perfect eStores</strong>, nuestra herramienta de Revenue Growth Management basada en los fundamentos online, monitorea y potencia tu ejecución en la góndola digital y en la IA. <strong>Digital Sales Tracking</strong> consolida tus ventas por retailer y los datos de mercado en un tablero dinámico para entender su evolución y decidir mejor.",
s5_ch="Los faltantes de inventario, los errores de precio y promoción y las malas posiciones en búsqueda cuestan ventas todos los días. Y los datos de venta de cada retailer llegan dispersos, en formatos distintos y tarde.",
s5_cards=[("PeS · Monitoreo Perfect eStore","Todos los básicos como disponibilidad, precio, promoción, contenido, ratings y posición en search, además de métricas sobre la visibilidad de tu marca en retailers y agentes de IA."),("PeS · Alertas e inteligencia competitiva","Alertas automáticas al equipo correcto y comparación de share de góndola y precios frente a la competencia."),("Digital Sales Tracking · Ventas consolidadas","Sell-out de cada retailer y de proveedores de datos de mercado como Nielsen o IQVIA, normalizado en una sola vista."),("Digital Sales Tracking · Tablero dinámico","Evolución de ventas, cruces con sell-in, inventario, precio y share, con la frecuencia que necesitas para decidir.")],
s5_out=["Menos ventas perdidas","Visibilidad en agentes de IA","Ventas consolidadas por retailer","Mejores decisiones de negocio"],
eco_measure="Medir y corregir",
chips=["Asesoría estratégica","Capacitación","eContent","Retail Media","PeS + Digital Sales Tracking"],
ai_p2="No entregamos una herramienta: diseñamos una nueva forma de gestionar el negocio y acompañamos su adopción hasta que genera resultados tangibles. Lo medimos por la calidad de las decisiones comerciales y su impacto en el P&L, no por la cantidad de casos implementados.",
ai_cta="Solicita tu diagnóstico",
ai_offer_p="Sin costo y sin compromiso: en cinco semanas, una propuesta concreta sobre el proceso con mayor impacto potencial en tu P&L.",
cl_p="Desde multinacionales globales hasta líderes regionales en consumo masivo, belleza, farma, mascotas y retail.",
ab_p1="Somos un equipo de <strong>especialistas en digital commerce, ventas e IA</strong> que ha liderado transformaciones comerciales dentro de las principales compañías de consumo del mundo.",
ab_p2="Por eso anteponemos el negocio a la tecnología: elegimos las herramientas que se ajustan a tus objetivos y te acompañamos hasta que los resultados se reflejan en tus ventas.",
p2_p="Co-creamos la hoja de ruta y definimos las soluciones del ecosistema que necesitas primero.",
p3_p="Construimos y operamos contenido, medios, analítica, capacitación y agentes de IA junto con tu equipo.",
p4_p="Medimos el impacto en ventas y escalamos lo que funciona a nuevos retailers y mercados.",
vi_channel="Visita nuestro canal de YouTube",
nw_p="Novedades y casos de uso publicados en nuestra página de LinkedIn.",
nw_follow="Síguenos en LinkedIn",
cta_h2="¿Listo para crecer?", cta_p="Una conversación concreta sobre tus retos de digital commerce y cómo convertirlos en crecimiento.",
cta_btn="Cuéntanos tu reto",
co_h2="Cuéntanos tu reto", co_p="Escríbenos y un especialista te responderá para escucharte y proponerte una solución.",
f_topic="¿En qué podemos ayudarte?", f_msg="Tu reto",
privacy_body="<p><em>[Pegar aquí el texto vigente de la Política de privacidad de beonglobal.co. Lo siguiente es una estructura de referencia.]</em></p><h3>Responsable del tratamiento</h3><p>BeOn — hello@beon.la</p><h3>Datos que recopilamos</h3><p>Los datos que envías a través del formulario de contacto (nombre, empresa, email, país y mensaje) y, solo si los aceptas, cookies de analítica.</p><h3>Finalidad</h3><p>Responder tu solicitud y mejorar este sitio.</p><h3>Tus derechos</h3><p>Puedes acceder, rectificar o eliminar tus datos escribiendo a hello@beon.la.</p>",
access_body="<p><em>[Pegar aquí la Declaración de accesibilidad vigente de beonglobal.co.]</em></p><p>Este sitio está diseñado conforme a WCAG 2.1 AA: navegación con teclado, contraste suficiente, textos alternativos en imágenes y soporte para movimiento reducido. Si encuentras alguna barrera, escríbenos a hello@beon.la.</p>",
ck_p="Utilizamos cookies necesarias para el funcionamiento del sitio y, con tu consentimiento, cookies de analítica (Google Analytics) para mejorarlo.",
js=dict(play="Reproducir video", formInvalid="Completa los campos obligatorios y acepta la política de privacidad.", formOk="Gracias. Te responderemos dentro de los próximos 2 días hábiles.", formErr="Ocurrió un error. Escríbenos a hello@beon.la.", formMail="Se abrió tu aplicación de correo con el mensaje listo para enviar."),
news_one=("News y casos de uso","Novedades, proyectos y resultados de BeOn, actualizados en LinkedIn.","Ver en LinkedIn"),
)
ES["why"]=[("target","Primero el negocio, después la tecnología","Expertos en estrategia comercial y digital commerce. La tecnología está al servicio de tus objetivos, no al revés."),
("globe","Alcance global, conocimiento local","Mejores prácticas globales con equipos que conocen los retailers, los shoppers y las reglas de cada mercado."),
("spark","IA integrada y adoptada","Integramos IA en cada solución y acompañamos a los equipos comerciales para que la adopten y obtengan el máximo valor."),
("chart","Decisiones basadas en datos","Cada recomendación se sustenta en datos, desde la góndola digital hasta la atribución de retail media y la evolución de tus ventas."),
("bolt","De la estrategia a la ejecución","No solo asesoramos: construimos, operamos y optimizamos junto con tu equipo."),
("star","Especialistas en categoría","Nacimos para impulsar el crecimiento de consumo masivo, belleza, farma y mascotas. Conocer la categoría acelera los resultados.")]

EN.update(
s5_t="PeS & Digital Sales Tracking",
s5_short="Measure and fix everything happening on the digital shelf and in AI chats, every day. Analyze how your sales evolve and make better business decisions.",
s5_lead="Two tools working together. <strong>PeS · Perfect eStores</strong>, our Revenue Growth Management tool based on online fundamentals, monitors and boosts your execution on the digital shelf and in AI. <strong>Digital Sales Tracking</strong> consolidates your sales by retailer and market data in a dynamic dashboard to understand how they evolve and decide better.",
s5_ch="Out-of-stocks, price and promo errors and weak search positions cost sales every day — while sales data from each retailer arrives scattered, in different formats and late.",
s5_cards=[("PeS · Perfect eStore monitoring","All the basics — availability, price, promo, content, ratings and search rank — plus metrics on your brand's visibility across retailers and AI agents."),("PeS · Alerts & competitive intelligence","Automatic alerts to the right team, and share of shelf and pricing benchmarked against competitors."),("Digital Sales Tracking · Consolidated sales","Sell-out from every retailer and from market data providers such as Nielsen or IQVIA, normalized in a single view."),("Digital Sales Tracking · Dynamic dashboard","Sales evolution, crossed with sell-in, stock, pricing and share, at the frequency you need to decide.")],
s5_out=["Fewer lost sales","Visibility in AI agents","Consolidated sales by retailer","Better business decisions"],
chips=["Strategic Advisory","Training","eContent","Retail Media","PeS + Digital Sales Tracking"],
)

# ───────── Ronda 4: textos legales de la web original + teléfono ─────────
import json as _json
_L = _json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'legales.json'), encoding='utf-8'))
def _fix(h):
    return (h.replace('VValidity','Validity').replace('mailto:hello@beon.la.','mailto:hello@beon.la')
             .replace('>hello@beon.la.</a>','>hello@beon.la</a>.'))
_src = lambda u: f'<p class="legal-src">Fuente: <a href="{u}" target="_blank" rel="noopener">{u}</a></p>'
ES["privacy_body"] = '<div class="legal">' + _fix(_L['es_privacy']['html']) + '</div>'
EN["privacy_body"] = '<div class="legal">' + _fix(_L['en_privacy']['html']) + '</div>'
ES["access_body"]  = '<div class="legal">' + _fix(_L['es_access']['html']) + '</div>'
EN["access_body"]  = '<div class="legal">' + """<p>BeOn Digital Transformation Partners is committed to making its website accessible, in accordance with Royal Decree 1112/2018, of 7 September, on the accessibility of public sector websites and mobile applications.</p>
<p>This accessibility statement applies to the beon.la website:</p>
<h3>Compliance status</h3>
<p>This website is partially compliant with RD 1112/2018 due to the exceptions and the non-compliance of the aspects indicated in the following section.</p>
<h3>Non-accessible content</h3>
<p>The content listed below is not accessible for the following reasons:</p>
<p>Non-compliance with RD 1112/2018</p>
<p>There may be PDF and other office documents published after 20 September 2018 that do not fully meet the accessibility requirements. Fully accessible documents can be requested by writing to <a href="mailto:hello@beon.la">hello@beon.la</a>, which is also the address for complaints and enquiries.</p>
<p>There may be occasional code editing errors on some web pages. [4.1.1 Parsing]</p>
<p>Disproportionate burden</p>
<p>Not applicable.</p>
<p>Content outside the scope of the applicable legislation</p>
<p>There may be PDF or other office files published before 20 September 2018 that do not fully meet all accessibility requirements, although efforts have been made to ensure that most of them do.</p>
<h3>Preparation of the next accessibility statement</h3>
<p>This statement was prepared on 24/04/2025.</p>
<p>The method used to prepare the statement was a self-assessment carried out by Ciudad Aumentada Global Ventures, S.L.</p>
<h3>Comments and contact details</h3>
<p>You can submit communications regarding accessibility requirements (article 10.2.a of RD 1112/2018), for example:</p>
<p>Report any possible non-compliance by this website</p>
<p>Report other difficulties in accessing the content</p>
<p>Submit any other question or suggestion for improving the accessibility of the website through the contact email: <a href="mailto:hello@beon.la">hello@beon.la</a></p>
<p>You can submit:</p>
<p>A complaint regarding compliance with the requirements of RD 1112/2018, or</p>
<p>A request for accessible information regarding:</p>
<p>Content excluded from the scope of RD 1112/2018 as established in article 3, section 4</p>
<p>Content exempt from compliance with accessibility requirements because it would impose a disproportionate burden</p>
<p>A request for accessible information must clearly state the facts, reasons and request that show it is a reasonable and legitimate request.</p>
<p>Complaints and claims about accessible information will be submitted by email (<a href="mailto:hello@beon.la">hello@beon.la</a>) and will be received and handled by the Information Systems area of the developer company.</p>
<h3>Optional content</h3>
<p>This portal is designed so that text size and colour, as well as the page background, can be changed using standard browser settings.</p>
<p>To change the font size in the main graphical browsers, use the following menus:</p>
<p>Internet Explorer, Mozilla and Firefox: View &gt; Text Size</p>
<p>Opera: View &gt; Zoom</p>
<p>Safari: View &gt; Make Text Bigger</p>
<p>Chrome: Customize and control &gt; Text size</p>
<p>To change the size of everything on the page:</p>
<p>Ctrl + + to increase it</p>
<p>Ctrl + – to decrease it</p>
<p>Ctrl + 0 restores the original text size</p>""" + '</div>'
ES["co_phone"]="Teléfono"; EN["co_phone"]="Phone"
ES["js"]["formSending"]="Enviando…"; EN["js"]["formSending"]="Sending…"

# Ronda 5: nombre del paso 5
ES["s5_t"]="PeS - Digital Shelf Analytics y Digital Sales Tracking"
EN["s5_t"]="PeS - Digital Shelf Analytics & Digital Sales Tracking"
ES["s5_lead"]=ES["s5_lead"].replace("<strong>PeS · Perfect eStores</strong>, nuestra herramienta","<strong>PeS - Digital Shelf Analytics</strong> (Perfect eStores), nuestra herramienta")
EN["s5_lead"]=EN["s5_lead"].replace("<strong>PeS · Perfect eStores</strong>, our","<strong>PeS - Digital Shelf Analytics</strong> (Perfect eStores), our")
ES["vs_h1"]="Lo habitual"; ES["vs_h2"]="Nuestro enfoque"
EN["vs_h1"]="The usual approach"; EN["vs_h2"]="Our approach"

# ───────── Ronda 6: eCatalog como solución 04 del ecosistema ─────────
SOL_KEYS[:] = ["s1","s2","s3","s6","s4","s5"]
ES.update(
eco_central="Centralizar",
s6_t="eCatalog",
s6_short="Una única fuente de verdad del contenido visual y de copywriting para marcas y retailers.",
s6_lead="eCatalog es la fuente única de verdad (One Source of Truth) del eContent de tu marca: reúne en un solo lugar los assets visuales y el copywriting de cada producto, aprobados y actualizados, para que tu equipo y tus retailers trabajen siempre con la versión correcta.",
s6_ch="El contenido de producto vive disperso entre carpetas, correos y planillas. Cada retailer recibe versiones distintas y desactualizadas, y aplicar un cambio en todos los canales lleva semanas.",
s6_cards=[("Contenido centralizado por SKU","Imágenes, galerías, contenido A+ y textos SEO/GEO de cada producto, en un solo catálogo."),("Versiones aprobadas","Solo se publica el contenido validado por la marca, con control de versiones."),("Acceso para retailers","Cada retailer accede al contenido vigente, listo para publicar en su plataforma."),("Conectado al ecosistema","Recibe lo que crea eContent PDP Booster y alimenta la sindicación y el monitoreo de PeS.")],
s6_out=["Una sola versión del contenido","Consistencia en todos los retailers","Lanzamientos más rápidos"],
chips=["Asesoría estratégica","Capacitación","eContent","eCatalog","Retail Media","PeS + Digital Sales Tracking"],
)
EN.update(
eco_central="Centralize",
s6_t="eCatalog",
s6_short="One Source of Truth for brands' and retailers' visual and copywriting eContent.",
s6_lead="eCatalog is the One Source of Truth for your brand's eContent: it brings together the visual assets and copywriting of every product — approved and up to date — so your team and your retailers always work with the right version.",
s6_ch="Product content is scattered across folders, emails and spreadsheets. Each retailer receives different, outdated versions, and rolling out a change across every channel takes weeks.",
s6_cards=[("Centralized content by SKU","Images, galleries, A+ content and SEO/GEO copy for every product, in a single catalog."),("Approved versions","Only brand-validated content is published, with version control."),("Retailer access","Each retailer accesses current content, ready to publish on its platform."),("Connected to the ecosystem","Receives what eContent PDP Booster creates and feeds syndication and PeS monitoring.")],
s6_out=["One version of the content","Consistency across retailers","Faster launches"],
chips=["Strategic Advisory","Training","eContent","eCatalog","Retail Media","PeS + Digital Sales Tracking"],
)
ES["login"]="Acceso"; EN["login"]="Login"

# ───────── Ronda 7: Novedades → "Lo último de BeOn" + "Lo último en Digital Commerce" (news.beonglobal.co) ─────────
ES.update(
nw_h2="Lo último de BeOn",
dcw_h2="Lo último en Digital Commerce",
dcw_p="Nuestro reporte semanal con lo más relevante del digital commerce en consumo masivo, belleza, mascotas y consumer health: Latinoamérica y benchmark global.",
dcw_meta="Edición semanal",
dcw_card="Cada semana, las noticias que importan seleccionadas y analizadas por nuestro equipo, con el archivo completo de ediciones anteriores para consultar.",
dcw_tag_list=["Consumo masivo","Belleza","Mascotas","Consumer health","LatAm y benchmark global"],
dcw_btn="Ver las novedades",
)
EN.update(
nw_h2="Latest from BeOn",
dcw_h2="Latest in Digital Commerce",
dcw_p="Our weekly report on what matters in digital commerce across CPG, Beauty, Pet Care and Consumer Health — Latin America plus a global benchmark.",
dcw_meta="Weekly edition",
dcw_card="Every week, the news that matters, selected and analyzed by our team, with the full archive of past editions to browse.",
dcw_tag_list=["CPG","Beauty","Pet Care","Consumer health","LatAm & global benchmark"],
dcw_btn="Read the news",
)

# Ronda 8: enlace al blog (URLs absolutas: funcionan hoy en el WordPress y después en la web nueva)
ES["blog_url"]="https://www.beonglobal.co/blog-news-beon/"; ES["blog_link"]="Lee también los artículos del blog de BeOn →"
EN["blog_url"]="https://www.beonglobal.co/en/blog-news-beon-eng/"; EN["blog_link"]="Read also the articles on the BeOn blog →"

# ───────── Declaración de accesibilidad actualizada (15/12/2026, WCAG 2.2 AA) ─────────
ES["access_body"] = '<div class="legal">' + _L['es_access']['html'] + '</div>'
EN["access_body"] = '<div class="legal">' + _L['en_access']['html'] + '</div>'
