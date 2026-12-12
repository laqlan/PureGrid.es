"""PureGrid Real Estate example: multi-page static site with live theme switcher.

Output: public/ejemplos/inmobiliaria/  (home, propiedad/<slug>/, zonas/<slug>/, comprar-en-espana/)
Run:    python3 tools/build_realestate.py
"""
import html, json, pathlib, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "public" / "ejemplos" / "inmobiliaria"
BASE = "/ejemplos/inmobiliaria"
WA = "34625086391"
e = lambda s: html.escape(str(s), quote=True)


def wa(t):
    return f"https://wa.me/{WA}?text={urllib.parse.quote(t)}"


DEMO_WA = wa("Hola Lachlan, he visto el ejemplo de inmobiliaria de PureGrid y quiero una web así.")

IMG = {
    "living": ("/ejemplos/img/realestate.webp", "/ejemplos/img/realestate-sm.webp", "Salón con vistas a la piscina y al mar"),
    "pool": ("/ejemplos/img/re_pool.webp", "/ejemplos/img/re_pool-sm.webp", "Piscina y terraza con pinos"),
    "bedroom": ("/ejemplos/img/re_bedroom.webp", "/ejemplos/img/re_bedroom-sm.webp", "Dormitorio principal con vistas al mar"),
    "newbuild": ("/ejemplos/img/re_newbuild.webp", "/ejemplos/img/re_newbuild-sm.webp", "Viviendas de obra nueva con piscina privada"),
    "town": ("/ejemplos/img/re_townhouse.webp", "/ejemplos/img/re_townhouse-sm.webp", "Interior con vigas de madera y balcón"),
    "terrace": ("/img/hero.webp", "/ejemplos/img/villas-sm.webp", "Terraza mediterránea al atardecer"),
}

AREAS = {
    "moraira": {
        "name": "Moraira",
        "tag": "Pueblo marinero, tranquilo todo el año",
        "img": "pool",
        "intro": "Moraira mantiene su escala de pueblo: un puerto deportivo, un castillo junto a la playa y calas de agua clara entre urbanizaciones de villas. Atrae tanto a familias que viven aquí todo el año como a compradores del norte de Europa que buscan una segunda residencia tranquila.",
        "body": "La vida gira en torno al puerto, el mercado de los viernes y los restaurantes del paseo. Las urbanizaciones como El Portet, Pla del Mar o San Jaime ofrecen vistas al mar a pocos minutos del centro, mientras que la zona de El Tesoro y Benimeit tiene parcelas más amplias y más privacidad.",
        "facts": [("Playas", "El Portet, L'Ampolla, Cala Andragó"), ("Colegios", "Internacionales en Benitachell y Jávea"), ("Aeropuerto", "Alicante · aprox. 1 h 10 min"), ("Vida diaria", "Abierto todo el año")],
        "prices": [("Apartamento / bungalow", "250.000 – 450.000 €"), ("Villa con piscina", "650.000 – 1.500.000 €"), ("Villa en primera línea", "desde 2.000.000 €")],
    },
    "javea": {
        "name": "Jávea",
        "tag": "Tres zonas, tres estilos de vida",
        "img": "living",
        "intro": "Jávea (Xàbia) combina un casco antiguo con mucha vida local, un puerto pesquero y la larga playa del Arenal, todo bajo el Montgó. Es una de las zonas con más servicios de la Marina Alta y con una comunidad internacional muy asentada.",
        "body": "El casco antiguo tiene casas de pueblo y comercio de siempre; el Puerto ofrece paseo marítimo y apartamentos con vistas; el Arenal es la zona de playa y restaurantes. En las laderas del Montgó y en zonas como Tosalet o Portitxol están las villas con más privacidad.",
        "facts": [("Playas", "Arenal, Granadella, Portitxol"), ("Colegios", "Varios internacionales en la zona"), ("Aeropuerto", "Alicante o Valencia · aprox. 1 h 20 min"), ("Vida diaria", "Hospital, mercados y servicios todo el año")],
        "prices": [("Apartamento en el Arenal", "300.000 – 600.000 €"), ("Casa en el casco antiguo", "280.000 – 500.000 €"), ("Villa en Montgó / Tosalet", "800.000 – 2.500.000 €")],
    },
    "benissa": {
        "name": "Benissa",
        "tag": "Pueblo auténtico y costa sin masificar",
        "img": "town",
        "intro": "Benissa tiene dos caras: un casco histórico de interior, con su catedral y calles empedradas, y cuatro kilómetros de costa con calas tranquilas como La Fustera o Les Bassetes, donde se concentran las villas y la obra nueva.",
        "body": "Es una buena opción para quien busca precios algo más contenidos que en Moraira o Jávea sin renunciar a la costa. La zona de costa está a pocos minutos de Calpe y de Moraira, y el pueblo mantiene un ritmo local todo el año.",
        "facts": [("Calas", "La Fustera, Les Bassetes, Cala Pinets"), ("Conexión", "AP-7 y N-332 a pocos minutos"), ("Aeropuerto", "Alicante · aprox. 1 h"), ("Vida diaria", "Pueblo con servicios todo el año")],
        "prices": [("Casa en el casco antiguo", "180.000 – 380.000 €"), ("Villa en la costa", "600.000 – 1.400.000 €"), ("Obra nueva", "desde 850.000 €")],
    },
}

L = [
    dict(slug="villa-el-portet-moraira", ref="PG-RE-101", title="Villa de diseño con vistas abiertas al mar", type="Villa", area="moraira", zone="El Portet",
         price=1950000, beds=4, baths=3, built=320, plot=1100, pool=True, status="Nuevo", energy="B", year=2019,
         imgs=["living", "pool", "bedroom", "terrace"],
         desc=["Villa contemporánea en una de las calles más tranquilas de El Portet, con el salón, la cocina y la terraza principal orientados al mar. Las grandes correderas conectan el interior con la piscina infinita y una zona de comedor exterior cubierta.",
               "Los cuatro dormitorios tienen baño propio o compartido y armarios empotrados; el principal ocupa la planta alta con terraza privada. Garaje para dos coches, aerotermia y suelo radiante en toda la casa."],
         features=["Piscina infinita climatizada", "Suelo radiante y aerotermia", "Garaje doble", "Vistas al mar desde todas las plantas", "A 5 min a pie de la playa"]),
    dict(slug="apartamento-arenal-javea", ref="PG-RE-102", title="Apartamento a pasos de la playa del Arenal", type="Apartamento", area="javea", zone="Arenal",
         price=485000, beds=2, baths=2, built=95, plot=0, pool=True, status="", energy="C", year=2008,
         imgs=["bedroom", "living", "pool"],
         desc=["Apartamento luminoso en un residencial con jardines y piscina comunitaria, a dos minutos andando de la playa y de los restaurantes del Arenal. Ideal como vivienda habitual o para disfrutarlo y alquilarlo parte del año.",
               "Salón con salida a una terraza de 18 m², cocina independiente, dos dormitorios dobles y dos baños completos. Plaza de garaje y trastero incluidos."],
         features=["Piscina comunitaria", "Terraza de 18 m²", "Plaza de garaje y trastero", "Licencia turística posible (consultar)", "Ascensor"]),
    dict(slug="casa-de-pueblo-benissa", ref="PG-RE-103", title="Casa de pueblo restaurada en el casco histórico", type="Casa de pueblo", area="benissa", zone="Casco antiguo",
         price=365000, beds=3, baths=2, built=140, plot=0, pool=False, status="Bajada de precio", energy="D", year=1920,
         imgs=["town", "bedroom", "living"],
         desc=["Casa de principios del siglo XX restaurada con respeto: vigas de madera vistas, suelos de barro cocido y carpintería nueva. Está a pocos pasos de la plaza y de la catedral, con todo a mano sin necesitar el coche.",
               "Tres plantas con salón comedor, cocina abierta, tres dormitorios y una terraza en la cubierta con vistas al valle y, al fondo, al mar."],
         features=["Restaurada en 2021", "Terraza en cubierta", "Vigas y suelos originales", "A pie de todos los servicios", "Ideal vivienda habitual"]),
    dict(slug="residencial-les-bassetes", ref="PG-RE-104", title="Residencial Les Bassetes · 4 viviendas de obra nueva", type="Obra nueva", area="benissa", zone="Les Bassetes",
         price=895000, beds=3, baths=3, built=180, plot=420, pool=True, status="Obra nueva", energy="A", year=2027,
         imgs=["newbuild", "pool", "bedroom", "living"], newbuild=True,
         desc=["Cuatro viviendas pareadas en ladera, cada una con piscina privada, jardín y vistas al mar sobre la cala de Les Bassetes. Arquitectura mediterránea contemporánea, materiales naturales y eficiencia energética A.",
               "Entrega prevista en el segundo trimestre de 2027. Todavía se pueden elegir acabados de cocina, suelos y baños. Pagos escalonados durante la obra con aval bancario sobre las cantidades entregadas."],
         features=["Piscina privada en cada vivienda", "Certificación energética A", "Placas solares y aerotermia", "Acabados a elegir", "Aval bancario de cantidades"]),
    dict(slug="villa-fanadix-benissa", ref="PG-RE-105", title="Villa mediterránea con jardín maduro y piscina", type="Villa", area="benissa", zone="Fanadix",
         price=1150000, beds=4, baths=3, built=260, plot=1400, pool=True, status="", energy="C", year=2004,
         imgs=["pool", "terrace", "bedroom"],
         desc=["Villa de estilo mediterráneo en una parcela llana con pinos, olivos y un jardín de bajo mantenimiento. Varias terrazas para seguir el sol durante el día y una piscina con zona chill-out.",
               "Distribución en una sola planta principal, más un apartamento de invitados independiente. A cinco minutos de las calas de Benissa y de los servicios de Moraira."],
         features=["Parcela llana de 1.400 m²", "Apartamento de invitados", "Vivienda en una planta", "Barbacoa y cocina exterior", "Riego automático"]),
    dict(slug="atico-puerto-javea", ref="PG-RE-106", title="Ático con terraza frente al puerto", type="Apartamento", area="javea", zone="Puerto",
         price=620000, beds=3, baths=2, built=120, plot=0, pool=False, status="Reservado", energy="C", year=2012,
         imgs=["town", "living", "bedroom"],
         desc=["Ático con una terraza de 40 m² mirando al puerto pesquero y al Cabo de San Antonio. Muy cerca del paseo, la lonja y los restaurantes.",
               "Salón amplio, cocina abierta y tres dormitorios. Edificio pequeño y bien mantenido, con ascensor y plaza de garaje."],
         features=["Terraza de 40 m²", "Vistas al puerto", "Ascensor", "Plaza de garaje", "Todo a pie"]),
    dict(slug="bungalow-pla-del-mar-moraira", ref="PG-RE-107", title="Bungalow junto al mar con piscina comunitaria", type="Apartamento", area="moraira", zone="Pla del Mar",
         price=289000, beds=2, baths=1, built=70, plot=0, pool=True, status="Nuevo", energy="E", year=1998,
         imgs=["town", "pool"],
         desc=["Bungalow en planta baja con jardín propio en un complejo pequeño junto al paseo marítimo de Pla del Mar. Una opción práctica para empezar en Moraira o como segunda residencia.",
               "Dos dormitorios, baño reformado, cocina abierta y un porche orientado al sur. Piscina comunitaria y aparcamiento."],
         features=["Jardín privado", "Orientación sur", "Piscina comunitaria", "A 3 min de la playa", "Bajos gastos de comunidad"]),
    dict(slug="villa-montgo-javea", ref="PG-RE-108", title="Villa en las laderas del Montgó con vistas al valle y al mar", type="Villa", area="javea", zone="Montgó",
         price=1480000, beds=5, baths=4, built=410, plot=2000, pool=True, status="", energy="B", year=2016,
         imgs=["terrace", "pool", "living", "bedroom"],
         desc=["Villa amplia y luminosa en la parte alta del Montgó, con vistas que abarcan el valle de Jávea hasta el mar. Pensada para vivir todo el año: despacho, gimnasio y bodega.",
               "Cinco dormitorios, cuatro baños, cocina con isla y una piscina de 12 metros rodeada de jardín mediterráneo. Total privacidad en una parcela de 2.000 m²."],
         features=["Parcela de 2.000 m²", "Despacho y gimnasio", "Piscina de 12 m", "Garaje para 3 coches", "Sistema domótico"]),
]
BY_SLUG = {x["slug"]: x for x in L}

THEMES = [
    ("mediterraneo", "Mediterráneo", "Luminoso, azul y arena", ["#fbfaf7", "#2f6f8f", "#c9a96e"]),
    ("nocturno", "Nocturno", "Oscuro y cinematográfico", ["#141517", "#c8a56a", "#f1ece4"]),
    ("clasico", "Clásico", "Crema y verde inglés", ["#f5f0e6", "#2e4a3b", "#a67c45"]),
    ("nordico", "Nórdico", "Minimal y muy limpio", ["#f4f4f1", "#222222", "#8a9a8b"]),
]


def money(n):
    return f"{n:,.0f}".replace(",", ".") + " €"


def logo():
    return '''<svg viewBox="0 0 48 48" class="mk" aria-hidden="true"><rect x="2" y="2" width="44" height="44" fill="none" stroke="currentColor" stroke-width="1.4"/><path d="M10 26 24 13l14 13" fill="none" stroke="var(--accent)" stroke-width="2.2"/><path d="M15 23v14h18V23" fill="none" stroke="currentColor" stroke-width="1.4"/><path d="M21 37v-7h6v7" fill="none" stroke="var(--accent)" stroke-width="1.6"/></svg>'''


ICON = {
    "bed": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 18V7m0 6h18v5M21 13a3 3 0 0 0-3-3h-7v3M7 11.5a1.5 1.5 0 1 0 0-.01"/></svg>',
    "bath": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h16v2a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5zM6 12V6a2 2 0 0 1 4 0M7 19l-1 2M17 19l1 2"/></svg>',
    "area": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 4h16v16H4zM4 9h5V4M20 15h-5v5"/></svg>',
    "pool": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 17c2 1.5 4 1.5 6 0s4-1.5 6 0 4 1.5 6 0M8 14V5a2 2 0 0 1 4 0M16 14V5a2 2 0 0 0-4 0M8 8h8M8 11h8"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>',
}
WA_ICON = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" class="wa"><path d="M12.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.88 11.88 0 0 0 5.68 1.45c6.55 0 11.89-5.34 11.89-11.89S18.6 0 12.05 0zm0 21.79a9.87 9.87 0 0 1-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 0 1-1.51-5.26c0-5.45 4.44-9.88 9.89-9.88s9.88 4.43 9.88 9.88-4.44 9.89-9.89 9.89zm5.42-7.41c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.08-.3-.15-1.26-.46-2.39-1.48-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.6.13-.14.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.03-.52-.07-.15-.67-1.61-.91-2.2-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48s1.06 2.88 1.21 3.07c.15.2 2.1 3.2 5.08 4.49 2.48 1.07 2.99.86 3.53.8.57-.06 1.76-.72 2.01-1.41.25-.7.25-1.29.17-1.41-.07-.13-.27-.2-.57-.35z"/></svg>'


def head(title, desc, preload=None, extra=""):
    pre = f'<link rel="preload" as="image" href="{preload}">' if preload else ""
    return f"""<!doctype html>
<html lang="es" data-theme="mediterraneo">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc[:158])}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<script>try{{var t=new URLSearchParams(location.search).get('tema')||localStorage.getItem('pg-re-tema');if(t)document.documentElement.dataset.theme=t}}catch(_){{}}</script>
<link rel="preload" as="font" type="font/woff2" href="/ejemplos/fonts/manrope-latin-400-normal.woff2" crossorigin>
{pre}
<link rel="stylesheet" href="{BASE}/re.css">
{extra}
</head>
<body>
<div class="demo">Web de ejemplo creada por <a href="/">PureGrid</a> · Inmobiliaria ficticia · <a href="{e(DEMO_WA)}" target="_blank" rel="noopener">Quiero una web así</a></div>
"""


def header(active=""):
    items = [("Comprar", f"{BASE}/#propiedades"), ("Obra nueva", f"{BASE}/propiedad/residencial-les-bassetes/"), ("Vender", f"{BASE}/#valorar"),
             ("Zonas", f"{BASE}/#zonas"), ("Comprar en España", f"{BASE}/comprar-en-espana/")]
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if n == active else ""}>{n}</a>' for n, h in items)
    return f"""<header class="hd"><div class="w hdi">
<a href="{BASE}/" class="logo" aria-label="PureGrid Real Estate, inicio">{logo()}<span class="lt"><b>PureGrid</b><small>Real Estate</small></span></a>
<nav class="nav">{nav}</nav>
<div class="hda"><span class="langs" title="Atendemos en estos idiomas">ES · EN · DE · NL</span><a class="btn sm" href="{BASE}/#valorar">Valorar mi casa</a>
<details class="mnav"><summary aria-label="Menú"><span></span><span></span></summary><div class="mpanel">{nav}<a href="{BASE}/#valorar" class="btn">Valorar mi casa</a></div></details></div>
</div></header>"""


def footer():
    areas = "".join(f'<a href="{BASE}/zonas/{k}/">Casas en venta en {v["name"]}</a>' for k, v in AREAS.items())
    themes = "".join(f'<button type="button" data-t="{k}" aria-pressed="false"><span class="sw">{"".join(f"<i style=background:{c}></i>" for c in cs)}</span><span class="tn"><b>{n}</b><small>{d}</small></span></button>' for k, n, d, cs in THEMES)
    return f"""<footer class="ft"><div class="w fti">
<div><a href="{BASE}/" class="logo">{logo()}<span class="lt"><b>PureGrid</b><small>Real Estate</small></span></a>
<p>Agencia inmobiliaria en la Costa Blanca Norte. Compra, venta y obra nueva en Moraira, Jávea y Benissa.</p>
<p class="muted">Av. del Mediterráneo, Moraira (Alicante) · Lun–Vie 9:30–18:30 · Sáb con cita</p></div>
<div><h4>Zonas</h4>{areas}</div>
<div><h4>Guías</h4><a href="{BASE}/comprar-en-espana/">Comprar en España siendo extranjero</a><a href="{BASE}/comprar-en-espana/#costes">Costes de compra</a><a href="{BASE}/comprar-en-espana/#nie">Cómo obtener el NIE</a><a href="{BASE}/#valorar">Valoración gratuita</a></div>
</div><p class="w legal">© PureGrid Real Estate — empresa ficticia. Web de ejemplo diseñada por <a href="/">PureGrid</a> · <a href="/#ejemplos">Ver más ejemplos</a></p></footer>
<div class="tsw" id="tsw">
<button type="button" class="tsw-btn" aria-expanded="false" aria-controls="tsw-p"><span class="dot"></span>Cambiar estilo</button>
<div class="tsw-p" id="tsw-p" role="dialog" aria-label="Estilos de la web"><p class="tsw-h">Prueba estilos en vivo<small>La misma web, cuatro personalidades. Tu web se diseña con la tuya.</small></p>{themes}</div>
</div>
<a class="fab" href="{e(DEMO_WA)}" target="_blank" rel="noopener">{WA_ICON}<span>Quiero una web así</span></a>
<script src="{BASE}/re.js" defer></script>
</body></html>"""


def card(x, lazy=True):
    im = IMG[x["imgs"][0]]
    tag = f'<span class="tag{" res" if x["status"] == "Reservado" else ""}">{e(x["status"])}</span>' if x["status"] else ""
    price = ("desde " if x.get("newbuild") else "") + money(x["price"])
    pool = f'<span>{ICON["pool"]}Piscina</span>' if x["pool"] else ""
    return f"""<article class="card" data-area="{x['area']}" data-type="{e(x['type'])}" data-beds="{x['beds']}" data-price="{x['price']}" data-pool="{int(x['pool'])}">
<a href="{BASE}/propiedad/{x['slug']}/" class="cl" aria-label="{e(x['title'])}"></a>
<div class="ph"><img src="{im[1]}" alt="{e(im[2])}" {'loading="lazy"' if lazy else ''} width="640" height="427">{tag}</div>
<div class="cb"><p class="loc">{ICON['pin']}{e(AREAS[x['area']]['name'])} · {e(x['zone'])}</p>
<h3>{e(x['title'])}</h3>
<p class="specs"><span>{ICON['bed']}{x['beds']}</span><span>{ICON['bath']}{x['baths']}</span><span>{ICON['area']}{x['built']} m²</span>{pool}</p>
<p class="pr"><b>{price}</b><span class="ref">{x['ref']}</span></p></div></article>"""


def opt(v, t, sel=False):
    return f'<option value="{e(v)}"{" selected" if sel else ""}>{e(t)}</option>'


def home():
    types = sorted({x["type"] for x in L})
    cards = "".join(card(x, i > 2) for i, x in enumerate(L))
    nb = BY_SLUG["residencial-les-bassetes"]
    areas = "".join(f"""<a class="area" href="{BASE}/zonas/{k}/"><img src="{IMG[v['img']][1]}" alt="" loading="lazy" width="640" height="427"><span><b>{v['name']}</b><small>{v['tag']}</small></span></a>""" for k, v in AREAS.items())
    ld = {"@context": "https://schema.org", "@type": "RealEstateAgent", "name": "PureGrid Real Estate (ejemplo)", "areaServed": ["Moraira", "Jávea", "Benissa"], "address": {"@type": "PostalAddress", "addressLocality": "Moraira", "addressRegion": "Alicante", "addressCountry": "ES"}, "knowsLanguage": ["es", "en", "de", "nl"]}
    return head("PureGrid Real Estate · Casas en venta en Moraira, Jávea y Benissa",
                "Inmobiliaria en la Costa Blanca Norte. Villas, apartamentos y obra nueva en Moraira, Jávea y Benissa, con atención en español, inglés, alemán y neerlandés.",
                IMG["living"][0], f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>') + header("Comprar") + f"""
<main>
<section class="hero"><img src="{IMG['living'][0]}" srcset="{IMG['living'][1]} 640w, {IMG['living'][0]} 1024w" sizes="100vw" alt="" width="1024" height="683" fetchpriority="high">
<div class="w hc"><p class="ey">Inmobiliaria en la Costa Blanca Norte</p>
<h1 class="d">Casas en Moraira, Jávea y Benissa, explicadas con claridad</h1>
<p class="lead">Precios reales, visitas sin prisas y un equipo que te acompaña en tu idioma de la primera llamada a la notaría.</p>
<form class="qs" action="#propiedades" onsubmit="return false">
<label><span>Zona</span><select data-f="area"><option value="">Todas</option>{''.join(opt(k, v['name']) for k, v in AREAS.items())}</select></label>
<label><span>Tipo</span><select data-f="type"><option value="">Todos</option>{''.join(opt(t, t) for t in types)}</select></label>
<label><span>Precio máx.</span><select data-f="price"><option value="">Sin límite</option>{''.join(opt(p, money(p)) for p in [300000, 500000, 750000, 1000000, 1500000])}</select></label>
<button type="button" class="btn ac" data-go>Buscar</button></form></div></section>

<div class="trust"><div class="w tri"><div><b>{len(L)}</b><span>propiedades visitadas por nosotros</span></div><div><b>4 idiomas</b><span>ES · EN · DE · NL</span></div><div><b>Valoración</b><span>gratuita en 48 h</span></div><div><b>Compra a distancia</b><span>visitas por videollamada</span></div></div></div>

<section id="propiedades" class="sec"><div class="w">
<div class="sh"><div><p class="ey">En venta</p><h2 class="d">Propiedades disponibles</h2></div>
<p class="count" aria-live="polite"><b id="cnt">{len(L)}</b> propiedades</p></div>
<div class="filters" role="search">
<label><span>Zona</span><select data-f="area"><option value="">Todas</option>{''.join(opt(k, v['name']) for k, v in AREAS.items())}</select></label>
<label><span>Tipo</span><select data-f="type"><option value="">Todos</option>{''.join(opt(t, t) for t in types)}</select></label>
<label><span>Dormitorios</span><select data-f="beds"><option value="">Cualquiera</option>{''.join(opt(b, f'{b}+') for b in [2, 3, 4, 5])}</select></label>
<label><span>Precio máx.</span><select data-f="price"><option value="">Sin límite</option>{''.join(opt(p, money(p)) for p in [300000, 500000, 750000, 1000000, 1500000])}</select></label>
<label class="chk"><input type="checkbox" data-f="pool"><span>Con piscina</span></label>
<label><span>Ordenar</span><select data-sort><option value="">Destacadas</option><option value="asc">Precio ↑</option><option value="desc">Precio ↓</option></select></label>
<button type="button" class="reset" data-reset>Limpiar</button></div>
<div class="grid" id="grid">{cards}</div>
<p class="empty" id="empty" hidden>No hay propiedades con esos filtros ahora mismo. <a href="{BASE}/#valorar">Déjanos tu búsqueda</a> y te avisamos cuando entre algo.</p>
</div></section>

<section id="obra-nueva" class="sec nb"><div class="w nbi">
<div class="nbimg"><img src="{IMG['newbuild'][0]}" alt="{e(IMG['newbuild'][2])}" loading="lazy" width="1024" height="683"></div>
<div><p class="ey">Obra nueva · Benissa</p><h2 class="d">Residencial Les Bassetes</h2>
<p>Cuatro viviendas con piscina privada y vistas a la cala. Entrega prevista en el segundo trimestre de 2027, con acabados todavía a elegir.</p>
<div class="prog"><div class="pb"><span style="width:45%"></span></div><p><b>45 %</b> de la obra completada · Estructura terminada</p></div>
<ul class="units"><li><span>Casa 1</span><b class="ok">Disponible</b><span>895.000 €</span></li><li><span>Casa 2</span><b class="no">Reservada</b><span>—</span></li><li><span>Casa 3</span><b class="ok">Disponible</b><span>925.000 €</span></li><li><span>Casa 4</span><b class="ok">Disponible</b><span>985.000 €</span></li></ul>
<a class="btn" href="{BASE}/propiedad/{nb['slug']}/">Ver la promoción</a></div></div></section>

<section id="zonas" class="sec"><div class="w"><p class="ey">Guías de zona</p><h2 class="d">¿Dónde te ves viviendo?</h2>
<p class="sub">Cada pueblo tiene su ritmo. Te contamos cómo es vivir en cada uno, qué precios esperar y qué hay cerca.</p>
<div class="areas">{areas}</div></div></section>

<section class="sec guide"><div class="w gi">
<div><p class="ey">Comprar desde el extranjero</p><h2 class="d">Comprar en España, paso a paso</h2>
<p>NIE, cuenta bancaria, abogado independiente, impuestos y notaría. Lo hemos resumido en una guía clara para compradores de fuera de España.</p>
<a class="btn ol" href="{BASE}/comprar-en-espana/">Leer la guía</a></div>
<ol class="steps"><li><b>NIE</b><span>Tu número de identificación de extranjero</span></li><li><b>Reserva y arras</b><span>Señal y contrato privado</span></li><li><b>Revisión legal</b><span>Abogado independiente</span></li><li><b>Notaría</b><span>Firma de la escritura y registro</span></li></ol>
</div></section>

<section id="valorar" class="sec val"><div class="w vi">
<div><p class="ey">Vender</p><h2 class="d">¿Cuánto vale tu casa?</h2>
<p>Te damos una valoración honesta basada en ventas reales de tu zona, no en lo que te gustaría oír. Sin compromiso y en 48 horas.</p>
<ul class="ticks"><li>Visita y estudio de mercado</li><li>Fotografía y vídeo profesional</li><li>Anuncio en cuatro idiomas</li></ul></div>
<form class="vform" data-demo>
<div class="r2"><label><span>Zona</span><select required><option value="">Elige</option>{''.join(opt(v['name'], v['name']) for v in AREAS.values())}<option>Otra zona de la Marina Alta</option></select></label>
<label><span>Tipo de propiedad</span><select required><option value="">Elige</option><option>Villa</option><option>Apartamento</option><option>Casa de pueblo</option><option>Parcela</option></select></label></div>
<div class="r2"><label><span>Dormitorios</span><input type="number" min="0" max="12" inputmode="numeric" placeholder="3"></label><label><span>m² construidos</span><input type="number" min="0" inputmode="numeric" placeholder="180"></label></div>
<label><span>Nombre</span><input required autocomplete="name"></label>
<div class="r2"><label><span>Teléfono o WhatsApp</span><input required type="tel" autocomplete="tel"></label><label><span>Email</span><input type="email" autocomplete="email"></label></div>
<button class="btn ac" type="submit">Solicitar valoración gratuita</button>
<p class="ok-msg" hidden>Gracias. <b>Esto es una web de ejemplo:</b> en tu web real, esta solicitud te llegaría al momento por email y WhatsApp.</p></form>
</div></section>
</main>""" + footer()


def listing(x):
    imgs = x["imgs"]
    main = IMG[imgs[0]]
    thumbs = "".join(f'<button type="button" class="th{" on" if i == 0 else ""}" data-src="{IMG[k][0]}" data-alt="{e(IMG[k][2])}"><img src="{IMG[k][1]}" alt="" loading="lazy" width="640" height="427"></button>' for i, k in enumerate(imgs))
    a = AREAS[x["area"]]
    new = x.get("newbuild")
    tax = [("IVA (vivienda nueva)", 0.10), ("Actos Jurídicos Documentados (AJD)", 0.015)] if new else [("Impuesto de Transmisiones (ITP)", 0.10)]
    tax += [("Notaría y registro", 0.01), ("Abogado independiente", 0.01)]
    rows = "".join(f"<tr><td>{n}</td><td>≈ {money(round(x['price'] * p, -2))}</td></tr>" for n, p in tax)
    total = round(x["price"] * sum(p for _, p in tax), -2)
    sims = [y for y in L if y is not x and (y["area"] == x["area"] or y["type"] == x["type"])][:3]
    if len(sims) < 3:
        sims += [y for y in L if y is not x and y not in sims][: 3 - len(sims)]
    feats = "".join(f"<li>{e(f)}</li>" for f in x["features"])
    status = f'<span class="tag{" res" if x["status"] == "Reservado" else ""}">{e(x["status"])}</span>' if x["status"] else ""
    nbblock = ""
    if new:
        nbblock = """<div class="box"><h3>Estado de la obra</h3><div class="prog"><div class="pb"><span style="width:45%"></span></div><p><b>45 %</b> completado · Entrega prevista: 2.º trimestre de 2027</p></div>
<ul class="units"><li><span>Casa 1 · 3 dorm. · 180 m²</span><b class="ok">Disponible</b><span>895.000 €</span></li><li><span>Casa 2 · 3 dorm. · 180 m²</span><b class="no">Reservada</b><span>—</span></li><li><span>Casa 3 · 3 dorm. · 195 m²</span><b class="ok">Disponible</b><span>925.000 €</span></li><li><span>Casa 4 · 4 dorm. · 215 m²</span><b class="ok">Disponible</b><span>985.000 €</span></li></ul>
<p class="muted">Forma de pago: 10 % a la reserva, 40 % durante la obra con aval bancario y 50 % a la entrega.</p></div>"""
    ld = {"@context": "https://schema.org", "@type": "Offer", "name": x["title"], "price": x["price"], "priceCurrency": "EUR",
          "itemOffered": {"@type": "SingleFamilyResidence" if x["type"] in ("Villa", "Obra nueva") else "Apartment", "numberOfRooms": x["beds"], "floorSize": {"@type": "QuantitativeValue", "value": x["built"], "unitCode": "MTK"},
                          "address": {"@type": "PostalAddress", "addressLocality": a["name"], "addressRegion": "Alicante", "addressCountry": "ES"}}}
    price = ("desde " if new else "") + money(x["price"])
    return head(f"{x['title']} · {a['name']} · {x['ref']} | PureGrid Real Estate",
                f"{x['type']} en venta en {a['name']} ({x['zone']}): {x['beds']} dormitorios, {x['baths']} baños, {x['built']} m². {price}. Ref. {x['ref']}.",
                main[0], f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>') + header() + f"""
<main class="w lp">
<nav class="crumbs" aria-label="Ruta"><a href="{BASE}/">Inicio</a> / <a href="{BASE}/#propiedades">En venta</a> / <a href="{BASE}/zonas/{x['area']}/">{a['name']}</a> / <span>{x['ref']}</span></nav>
<div class="lph"><div><p class="loc">{ICON['pin']}{a['name']} · {e(x['zone'])} {status}</p><h1 class="d">{e(x['title'])}</h1></div>
<div class="lpp"><b>{price}</b><span>Ref. {x['ref']}</span></div></div>
<div class="gal"><div class="gm"><img id="gmain" src="{main[0]}" srcset="{main[1]} 640w, {main[0]} 1024w" sizes="(max-width:900px) 100vw, 66vw" alt="{e(main[2])}" width="1024" height="683" fetchpriority="high"><span class="gc">{len(imgs)} fotos</span></div>
<div class="gt">{thumbs}</div></div>
<div class="lpg">
<div class="lpm">
<ul class="kf"><li>{ICON['bed']}<b>{x['beds']}</b><span>dormitorios</span></li><li>{ICON['bath']}<b>{x['baths']}</b><span>baños</span></li><li>{ICON['area']}<b>{x['built']} m²</b><span>construidos</span></li>{f"<li>{ICON['area']}<b>{x['plot']:,} m²".replace(',', '.') + "</b><span>parcela</span></li>" if x['plot'] else ''}<li>{ICON['pool']}<b>{'Sí' if x['pool'] else 'No'}</b><span>piscina</span></li></ul>
<h2 class="d s">Descripción</h2>{''.join(f'<p>{e(p)}</p>' for p in x['desc'])}
<h2 class="d s">Características</h2><ul class="feats">{feats}</ul>
<dl class="dl"><div><dt>Tipo</dt><dd>{e(x['type'])}</dd></div><div><dt>Año</dt><dd>{'Entrega 2027' if new else x['year']}</dd></div><div><dt>Certificado energético</dt><dd><span class="en en{x['energy']}">{x['energy']}</span></dd></div><div><dt>Referencia</dt><dd>{x['ref']}</dd></div></dl>
{nbblock}
<div class="box" id="costes"><h3>¿Cuánto cuesta comprarla en total?</h3><p class="muted">Estimación orientativa de gastos e impuestos para un comprador particular. Confírmala siempre con tu abogado.</p>
<table class="ct"><tbody><tr><td>Precio</td><td>{price}</td></tr>{rows}</tbody><tfoot><tr><td>Total estimado de gastos</td><td>≈ {money(total)}</td></tr></tfoot></table>
<a href="{BASE}/comprar-en-espana/#costes" class="lnk">Cómo se calculan estos costes →</a></div>
<div class="box zone"><img src="{IMG[a['img']][1]}" alt="" loading="lazy" width="640" height="427"><div><p class="ey">La zona</p><h3>{a['name']} · {e(x['zone'])}</h3><p>{e(a['tag'])}. {e(a['facts'][2][0])}: {e(a['facts'][2][1])}.</p><a href="{BASE}/zonas/{x['area']}/" class="lnk">Guía de {a['name']} →</a></div></div>
</div>
<aside class="lpa"><form class="enq" data-demo><h3>¿Te interesa?</h3><p class="muted">Te respondemos el mismo día, en tu idioma.</p>
<label><span>Nombre</span><input required autocomplete="name"></label>
<label><span>Email o teléfono</span><input required></label>
<label><span>Mensaje</span><textarea rows="3">Hola, me interesa la propiedad {x['ref']} y me gustaría recibir más información.</textarea></label>
<fieldset><legend>Quiero</legend><label class="chk"><input type="radio" name="v" checked><span>Visitarla en persona</span></label><label class="chk"><input type="radio" name="v"><span>Una visita por videollamada</span></label><label class="chk"><input type="radio" name="v"><span>Solo información</span></label></fieldset>
<button class="btn ac" type="submit">Enviar consulta</button>
<p class="ok-msg" hidden>Gracias. <b>Esto es una web de ejemplo:</b> en tu web real, esta consulta te llegaría al momento con la referencia de la propiedad.</p>
<p class="agent"><span class="av">MG</span><span><b>Marta García</b><small>Agente · ES · EN · DE</small></span></p></form></aside>
</div>
<section class="sim"><h2 class="d s">Propiedades similares</h2><div class="grid">{''.join(card(y) for y in sims)}</div></section>
</main>""" + footer()


def area_page(k):
    a = AREAS[k]
    items = [x for x in L if x["area"] == k]
    facts = "".join(f"<div><dt>{e(n)}</dt><dd>{e(v)}</dd></div>" for n, v in a["facts"])
    prices = "".join(f"<tr><td>{e(n)}</td><td>{e(v)}</td></tr>" for n, v in a["prices"])
    im = IMG[a["img"]]
    return head(f"Vivir en {a['name']}: guía de zona y casas en venta | PureGrid Real Estate",
                f"Guía para vivir en {a['name']} (Costa Blanca): ambiente, playas, servicios, precios orientativos y casas en venta. {a['tag']}.", im[0]) + header("Zonas") + f"""
<main>
<section class="hero sm"><img src="{im[0]}" srcset="{im[1]} 640w, {im[0]} 1024w" sizes="100vw" alt="" width="1024" height="683" fetchpriority="high">
<div class="w hc"><nav class="crumbs lt" aria-label="Ruta"><a href="{BASE}/">Inicio</a> / <a href="{BASE}/#zonas">Zonas</a> / <span>{a['name']}</span></nav><p class="ey">Guía de zona</p><h1 class="d">Vivir en {a['name']}</h1><p class="lead">{e(a['tag'])}</p></div></section>
<section class="sec"><div class="w ag">
<div class="prose"><p class="big">{e(a['intro'])}</p><p>{e(a['body'])}</p>
<h2 class="d s">Precios orientativos</h2><table class="ct"><tbody>{prices}</tbody></table><p class="muted">Rangos orientativos basados en la oferta habitual de la zona. Cada propiedad se valora de forma individual.</p></div>
<dl class="afacts">{facts}</dl></div></section>
<section class="sec alt"><div class="w"><p class="ey">En venta en {a['name']}</p><h2 class="d">{len(items)} propiedades disponibles</h2><div class="grid">{''.join(card(x) for x in items)}</div>
<p class="more"><a class="btn ol" href="{BASE}/#propiedades">Ver todas las propiedades</a></p></div></section>
</main>""" + footer()


def guide():
    steps = [
        ("nie", "1. Consigue tu NIE", "El NIE es tu número de identificación como extranjero en España. Lo necesitas para firmar en notaría, abrir una cuenta bancaria y pagar impuestos. Se solicita en una comisaría o en el consulado español de tu país, y también puede tramitarlo tu abogado con un poder."),
        ("banco", "2. Abre una cuenta bancaria en España", "Facilita el pago de impuestos, suministros y comunidad. Muchos bancos de la zona atienden en inglés y alemán."),
        ("reserva", "3. Reserva y contrato de arras", "Al elegir la casa se firma una reserva y después un contrato de arras, normalmente con una señal del 10 %. Si el comprador se retira pierde la señal; si se retira el vendedor, la devuelve duplicada."),
        ("abogado", "4. Revisión legal independiente", "Un abogado independiente comprueba que la propiedad no tiene cargas ni deudas, que lo construido coincide con lo registrado y que las licencias están en regla. En obra nueva revisa también los avales de las cantidades entregadas."),
        ("notaria", "5. Firma en notaría y registro", "La compraventa se firma ante notario, se paga el resto del precio y se entregan las llaves. Después se inscribe la escritura en el Registro de la Propiedad a tu nombre."),
        ("despues", "6. Después de la compra", "Cambio de suministros, alta en el IBI municipal y, si vas a alquilarla, licencia turística según la normativa de cada municipio. Podemos recomendarte gestores y empresas de mantenimiento."),
    ]
    sec = "".join(f'<section class="gs" id="{i}"><h2 class="d s">{e(t)}</h2><p>{e(b)}</p></section>' for i, t, b in steps)
    toc = "".join(f'<a href="#{i}">{e(t)}</a>' for i, t, _ in steps) + '<a href="#costes">Costes de compra</a>'
    ld = {"@context": "https://schema.org", "@type": "HowTo", "name": "Cómo comprar una casa en España siendo extranjero", "step": [{"@type": "HowToStep", "name": t, "text": b} for _, t, b in steps]}
    return head("Comprar casa en España siendo extranjero: guía paso a paso | PureGrid Real Estate",
                "Guía práctica para comprar una casa en la Costa Blanca desde el extranjero: NIE, cuenta bancaria, arras, abogado, notaría, impuestos y costes de compra.",
                None, f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>') + header("Comprar en España") + f"""
<main class="w gp">
<nav class="crumbs" aria-label="Ruta"><a href="{BASE}/">Inicio</a> / <span>Comprar en España</span></nav>
<p class="ey">Guía para compradores extranjeros</p><h1 class="d">Comprar una casa en España, paso a paso</h1>
<p class="big">Si vives fuera de España, comprar aquí puede parecer complicado. No lo es si sabes el orden de los pasos y cuentas con las personas adecuadas. Esto es lo que necesitas saber.</p>
<div class="gpg"><aside class="toc"><p class="ey">En esta guía</p>{toc}</aside>
<div class="prose">{sec}
<section class="gs" id="costes"><h2 class="d s">Costes de compra</h2><p>Además del precio, calcula entre un 10 % y un 13 % en impuestos y gastos. La cifra exacta depende de si la vivienda es nueva o de segunda mano y de los tipos vigentes en la Comunitat Valenciana.</p>
<table class="ct"><thead><tr><th>Concepto</th><th>Segunda mano</th><th>Obra nueva</th></tr></thead><tbody>
<tr><td>Impuesto principal</td><td>ITP ≈ 10 %</td><td>IVA 10 %</td></tr><tr><td>Actos Jurídicos Documentados</td><td>—</td><td>≈ 1,5 %</td></tr>
<tr><td>Notaría y registro</td><td>≈ 1 %</td><td>≈ 1 %</td></tr><tr><td>Abogado independiente</td><td>≈ 1 %</td><td>≈ 1 %</td></tr></tbody></table>
<p class="muted">Cifras orientativas para un comprador particular. Los tipos pueden cambiar y existen reducciones en algunos casos: confírmalos siempre con tu abogado o asesor fiscal.</p></section>
<div class="box cta"><h3>¿Compras desde fuera?</h3><p>Hacemos visitas por videollamada, te presentamos abogados independientes de confianza y coordinamos todo hasta la firma.</p><a class="btn ac" href="{BASE}/#propiedades">Ver propiedades</a></div>
</div></div></main>""" + footer()


CSS = r"""
@font-face{font-family:Manrope;src:url(/ejemplos/fonts/manrope-latin-400-normal.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:Manrope;src:url(/ejemplos/fonts/manrope-latin-600-normal.woff2) format("woff2");font-weight:600 700;font-display:swap}
@font-face{font-family:Manrope;src:url(/ejemplos/fonts/manrope-latin-800-normal.woff2) format("woff2");font-weight:800;font-display:swap}
@font-face{font-family:"DM Serif Display";src:url(/ejemplos/fonts/dm-serif-display-latin-400-normal.woff2) format("woff2");font-display:swap}
@font-face{font-family:"Cormorant Garamond";src:url(/ejemplos/fonts/cormorant-garamond-latin-500-normal.woff2) format("woff2");font-weight:500;font-display:swap}
@font-face{font-family:"Playfair Display";src:url(/ejemplos/fonts/playfair-display-latin-500-normal.woff2) format("woff2");font-weight:500;font-display:swap}
:root,[data-theme=mediterraneo]{--bg:#fbfaf7;--sf:#fff;--alt:#f1ede5;--ink:#1c2a33;--mu:#5f6b72;--ln:#e6e1d8;--accent:#2f6f8f;--a2:#b8955a;--onac:#fff;--disp:"DM Serif Display",Georgia,serif;--dw:400;--dls:-.01em;--r:8px;--rb:999px;--ov:linear-gradient(to top,rgba(14,32,44,.78),rgba(14,32,44,.18) 60%,rgba(14,32,44,.05));--ey:.22em;--sh:0 18px 40px -24px rgba(28,42,51,.35)}
[data-theme=nocturno]{--bg:#121315;--sf:#1a1b1e;--alt:#17181b;--ink:#f1ece4;--mu:#a39e95;--ln:#2c2d31;--accent:#c8a56a;--a2:#c8a56a;--onac:#121315;--disp:"Cormorant Garamond",Georgia,serif;--dw:500;--dls:0;--r:0px;--rb:0px;--ov:linear-gradient(to top,rgba(10,10,11,.9),rgba(10,10,11,.35) 60%,rgba(10,10,11,.15));--ey:.3em;--sh:0 20px 40px -20px rgba(0,0,0,.6);color-scheme:dark}
[data-theme=clasico]{--bg:#f5f0e6;--sf:#fbf8f1;--alt:#ece4d4;--ink:#1f2b24;--mu:#5d665f;--ln:#ddd4c3;--accent:#2e4a3b;--a2:#a67c45;--onac:#f5f0e6;--disp:"Playfair Display",Georgia,serif;--dw:500;--dls:-.01em;--r:2px;--rb:2px;--ov:linear-gradient(to top,rgba(24,36,29,.82),rgba(24,36,29,.2) 60%,rgba(24,36,29,.05));--ey:.2em;--sh:0 12px 30px -20px rgba(31,43,36,.4)}
[data-theme=nordico]{--bg:#f4f4f1;--sf:#fff;--alt:#eaeae5;--ink:#1e1f1f;--mu:#6b6b68;--ln:#e0e0db;--accent:#1e1f1f;--a2:#7d8f7e;--onac:#fff;--disp:Manrope,system-ui,sans-serif;--dw:700;--dls:-.035em;--r:16px;--rb:999px;--ov:linear-gradient(to top,rgba(0,0,0,.6),rgba(0,0,0,.08) 60%,transparent);--ey:.14em;--sh:0 10px 30px -18px rgba(0,0,0,.25)}
*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{font-family:Manrope,system-ui,sans-serif;background:var(--bg);color:var(--ink);line-height:1.6;-webkit-font-smoothing:antialiased;transition:background-color .35s,color .35s}
img{display:block;max-width:100%;height:auto}a{color:inherit;text-decoration:none}
button,input,select,textarea{font:inherit;color:inherit}
.w{max-width:1200px;margin:0 auto;padding:0 22px}
.d{font-family:var(--disp);font-weight:var(--dw);letter-spacing:var(--dls);line-height:1.08}
.ey{font-size:.7rem;font-weight:700;letter-spacing:var(--ey);text-transform:uppercase;color:var(--a2)}
.muted{color:var(--mu);font-size:.9rem}
svg{fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}
.demo{background:#0d0d0e;color:#eee7dc;font-size:.76rem;text-align:center;padding:7px 14px}.demo a{color:#e6cf9d;font-weight:700;text-decoration:underline;text-underline-offset:3px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;background:var(--ink);color:var(--bg);padding:14px 24px;font-size:.82rem;font-weight:700;letter-spacing:.04em;border-radius:var(--rb);border:1px solid transparent;cursor:pointer;transition:transform .2s,opacity .2s,background .3s}
.btn:hover{transform:translateY(-1px);opacity:.92}.btn.ac{background:var(--accent);color:var(--onac)}.btn.ol{background:transparent;color:var(--ink);border-color:var(--ink)}.btn.sm{padding:10px 16px;font-size:.76rem}
.hd{position:sticky;top:0;z-index:40;background:color-mix(in srgb,var(--bg) 90%,transparent);backdrop-filter:blur(12px);border-bottom:1px solid var(--ln)}
.hdi{display:flex;align-items:center;justify-content:space-between;gap:20px;height:72px}
.logo{display:flex;align-items:center;gap:10px}.mk{width:38px;height:38px;flex:none}
.lt{display:flex;flex-direction:column;line-height:1}.lt b{font-family:var(--disp);font-weight:var(--dw);font-size:1.16rem;letter-spacing:.14em;text-transform:uppercase}
.lt small{font-size:.6rem;font-weight:700;letter-spacing:.32em;text-transform:uppercase;color:var(--a2);margin-top:4px}
.nav{display:flex;gap:24px;font-size:.86rem;font-weight:600}.nav a{color:var(--mu)}.nav a:hover,.nav a[aria-current]{color:var(--ink)}
.hda{display:flex;align-items:center;gap:14px}.langs{font-size:.7rem;font-weight:700;letter-spacing:.12em;color:var(--mu)}
.mnav{display:none;position:relative}.mnav summary{list-style:none;cursor:pointer;width:40px;height:40px;display:grid;place-content:center;gap:6px}.mnav summary::-webkit-details-marker{display:none}
.mnav summary span{display:block;width:22px;height:1.6px;background:var(--ink)}
.mpanel{position:absolute;right:0;top:48px;background:var(--sf);border:1px solid var(--ln);border-radius:var(--r);box-shadow:var(--sh);padding:12px;display:flex;flex-direction:column;min-width:240px}
.mpanel a{padding:10px 8px;font-weight:600}.mpanel .btn{margin-top:6px}
.hero{position:relative;min-height:min(88vh,780px);display:flex;align-items:flex-end;color:#fff;overflow:hidden}
.hero.sm{min-height:min(62vh,560px)}
.hero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero:after{content:"";position:absolute;inset:0;background:var(--ov);transition:background .4s}
.hc{position:relative;z-index:1;padding:120px 22px 54px;width:100%}.hc .ey{color:#fff;opacity:.85}
.hc h1{font-size:clamp(2.3rem,6vw,4.4rem);max-width:17ch;margin:14px 0 14px}.lead{max-width:560px;font-size:1.06rem;opacity:.9}
.qs{margin-top:30px;display:grid;grid-template-columns:repeat(3,1fr) auto;gap:1px;background:var(--ln);border-radius:var(--r);overflow:hidden;max-width:820px;box-shadow:var(--sh)}
.qs label{background:var(--sf);color:var(--ink);padding:12px 16px;display:flex;flex-direction:column}
.qs label span,.filters label span,.vform label span,.enq label span{font-size:.66rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--mu)}
.qs select{border:0;background:transparent;padding:4px 0;font-weight:600;outline:none}
.qs .btn{border-radius:0;padding:0 30px}
.trust{background:var(--alt);border-bottom:1px solid var(--ln)}.tri{display:grid;grid-template-columns:repeat(4,1fr)}
.tri div{padding:22px 10px;text-align:center;border-right:1px solid var(--ln)}.tri div:last-child{border:0}
.tri b{display:block;font-family:var(--disp);font-weight:var(--dw);font-size:1.25rem}.tri span{font-size:.8rem;color:var(--mu)}
.sec{padding:84px 0}.sec.alt{background:var(--alt)}
h2.d{font-size:clamp(1.9rem,4.2vw,2.9rem);margin:10px 0 0}h2.d.s{font-size:1.6rem;margin:34px 0 12px}
.sub{color:var(--mu);max-width:560px;margin:12px 0 0}
.sh{display:flex;justify-content:space-between;align-items:flex-end;gap:20px;margin-bottom:26px}.count{color:var(--mu)}.count b{color:var(--ink)}
.filters{display:flex;flex-wrap:wrap;gap:10px;align-items:flex-end;padding:16px;background:var(--sf);border:1px solid var(--ln);border-radius:var(--r);margin-bottom:28px}
.filters label{display:flex;flex-direction:column;gap:4px;min-width:130px;flex:1}
.filters select,.vform input,.vform select,.enq input,.enq textarea{border:1px solid var(--ln);background:var(--bg);border-radius:calc(var(--r)*.75);padding:10px 12px;outline:none;width:100%}
.filters select:focus,.vform input:focus,.vform select:focus,.enq input:focus,.enq textarea:focus{border-color:var(--accent)}
.filters .chk{flex-direction:row;align-items:center;flex:0 0 auto;min-width:0;padding-bottom:10px;gap:8px}
.chk input{accent-color:var(--accent);width:16px;height:16px}.chk span{font-size:.86rem!important;letter-spacing:0!important;text-transform:none!important;color:var(--ink)!important;font-weight:600!important}
.reset{background:none;border:0;color:var(--mu);text-decoration:underline;cursor:pointer;padding:10px 4px;font-size:.84rem}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:26px}
.card{position:relative;background:var(--sf);border:1px solid var(--ln);border-radius:var(--r);overflow:hidden;transition:transform .3s,box-shadow .3s}
.card:hover{transform:translateY(-3px);box-shadow:var(--sh)}.card[hidden]{display:none}
.cl{position:absolute;inset:0;z-index:2}
.ph{position:relative;aspect-ratio:3/2;overflow:hidden;background:var(--alt)}.ph img{width:100%;height:100%;object-fit:cover;transition:transform .6s}.card:hover .ph img{transform:scale(1.04)}
.tag{position:absolute;left:14px;top:14px;background:var(--sf);color:var(--ink);font-size:.68rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;padding:6px 10px;border-radius:var(--rb)}
.tag.res{background:var(--ink);color:var(--bg)}
.loc .tag,.lph .tag{position:static;margin-left:8px;border:1px solid var(--ln)}
.cb{padding:18px 20px 20px}.loc{display:flex;align-items:center;gap:6px;font-size:.78rem;font-weight:700;color:var(--a2);letter-spacing:.03em}.loc svg{width:15px;height:15px}
.card h3{font-family:var(--disp);font-weight:var(--dw);letter-spacing:var(--dls);font-size:1.3rem;line-height:1.22;margin:8px 0 12px}
.specs{display:flex;flex-wrap:wrap;gap:16px;font-size:.84rem;color:var(--mu)}.specs span{display:flex;align-items:center;gap:6px}.specs svg{width:17px;height:17px}
.pr{display:flex;justify-content:space-between;align-items:baseline;margin-top:16px;padding-top:14px;border-top:1px solid var(--ln)}.pr b{font-size:1.1rem}.ref{font-size:.72rem;color:var(--mu);letter-spacing:.06em}
.empty{padding:40px;text-align:center;color:var(--mu)}.empty a{text-decoration:underline;color:var(--ink)}
.nb{background:var(--alt)}.nbi{display:grid;grid-template-columns:1.15fr .85fr;gap:56px;align-items:center}
.nbimg{border-radius:var(--r);overflow:hidden;box-shadow:var(--sh)}.nbi p{color:var(--mu);margin:14px 0}
.prog{margin:18px 0}.pb{height:6px;background:var(--ln);border-radius:9px;overflow:hidden}.pb span{display:block;height:100%;background:var(--accent)}.prog p{font-size:.84rem;color:var(--mu);margin:8px 0 0}
.units{list-style:none;border-top:1px solid var(--ln);margin:14px 0 24px}.units li{display:grid;grid-template-columns:1.4fr 1fr auto;gap:10px;padding:11px 0;border-bottom:1px solid var(--ln);font-size:.9rem}
.units .ok{color:#2f7d4f;font-size:.8rem}.units .no{color:var(--mu);font-size:.8rem;text-decoration:line-through}[data-theme=nocturno] .units .ok{color:#8bc79d}
.areas{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:34px}
.area{position:relative;border-radius:var(--r);overflow:hidden;aspect-ratio:4/5;color:#fff}.area img{width:100%;height:100%;object-fit:cover;transition:transform .7s}.area:hover img{transform:scale(1.05)}
.area:after{content:"";position:absolute;inset:0;background:var(--ov)}.area span{position:absolute;z-index:1;left:22px;right:22px;bottom:22px}.area b{display:block;font-family:var(--disp);font-weight:var(--dw);font-size:1.9rem;letter-spacing:var(--dls)}.area small{opacity:.88}
.guide{border-top:1px solid var(--ln)}.gi{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center}.gi p{color:var(--mu);margin:14px 0 22px}
.steps{list-style:none;counter-reset:s;border-top:1px solid var(--ln)}.steps li{counter-increment:s;display:grid;grid-template-columns:52px 1fr;padding:18px 0;border-bottom:1px solid var(--ln)}
.steps li:before{content:"0" counter(s);font-family:var(--disp);color:var(--a2);font-size:1.4rem;grid-row:span 2}.steps span{color:var(--mu);font-size:.9rem}
.val{background:var(--accent);color:var(--onac)}.val .ey{color:inherit;opacity:.75}.vi{display:grid;grid-template-columns:.9fr 1.1fr;gap:56px;align-items:start}.vi>div>p{opacity:.85;margin:14px 0}
.ticks{list-style:none}.ticks li{padding:6px 0 6px 26px;position:relative}.ticks li:before{content:"";position:absolute;left:2px;top:13px;width:12px;height:6px;border-left:2px solid currentColor;border-bottom:2px solid currentColor;transform:rotate(-45deg)}
.vform,.enq{background:var(--sf);color:var(--ink);padding:28px;border-radius:var(--r);display:grid;gap:14px;box-shadow:var(--sh)}
.vform label,.enq label{display:flex;flex-direction:column;gap:6px}.r2{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.ok-msg{background:var(--alt);padding:14px;border-radius:calc(var(--r)*.75);font-size:.88rem}
.crumbs{font-size:.8rem;color:var(--mu);padding:24px 0 18px}.crumbs a:hover{color:var(--ink)}.crumbs.lt{color:rgba(255,255,255,.8);padding:0 0 16px}
.lph{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;margin-bottom:22px}.lph h1{font-size:clamp(1.8rem,4vw,2.8rem);margin-top:8px;max-width:22ch}
.lpp{text-align:right;flex:none}.lpp b{display:block;font-size:1.7rem;font-family:var(--disp);font-weight:var(--dw)}.lpp span{font-size:.78rem;color:var(--mu)}
.gal{display:grid;grid-template-columns:1fr;gap:10px}.gm{position:relative;border-radius:var(--r);overflow:hidden;aspect-ratio:16/9;background:var(--alt)}.gm img{width:100%;height:100%;object-fit:cover;transition:opacity .25s}
.gc{position:absolute;right:14px;bottom:14px;background:rgba(0,0,0,.55);color:#fff;font-size:.74rem;padding:6px 10px;border-radius:var(--rb)}
.gt{display:flex;gap:10px;overflow-x:auto}.th{flex:0 0 140px;border:2px solid transparent;border-radius:calc(var(--r)*.75);overflow:hidden;cursor:pointer;background:none;opacity:.7;transition:opacity .2s}.th.on{border-color:var(--accent);opacity:1}.th img{aspect-ratio:3/2;object-fit:cover;width:100%}
.lpg{display:grid;grid-template-columns:1fr 360px;gap:48px;margin-top:34px;align-items:start}
.kf{list-style:none;display:grid;grid-template-columns:repeat(auto-fit,minmax(110px,1fr));border:1px solid var(--ln);border-radius:var(--r);background:var(--sf)}
.kf li{padding:16px;display:flex;flex-direction:column;align-items:flex-start;gap:2px;border-right:1px solid var(--ln)}.kf li:last-child{border:0}.kf svg{width:20px;height:20px;color:var(--a2);margin-bottom:4px}.kf b{font-size:1.1rem}.kf span{font-size:.76rem;color:var(--mu)}
.lpm>p{color:var(--mu);margin-bottom:12px;max-width:68ch}
.feats{list-style:none;columns:2;gap:24px}.feats li{padding:7px 0 7px 22px;position:relative;break-inside:avoid}.feats li:before{content:"";position:absolute;left:0;top:15px;width:10px;height:1.5px;background:var(--a2)}
.dl{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:var(--ln);border:1px solid var(--ln);border-radius:var(--r);overflow:hidden;margin:30px 0}.dl div{background:var(--sf);padding:14px}.dl dt{font-size:.68rem;color:var(--mu);text-transform:uppercase;letter-spacing:.1em;font-weight:700}.dl dd{font-weight:600;margin-top:4px}
.en{display:inline-block;padding:1px 10px;border-radius:4px;color:#fff;font-weight:800}.enA{background:#1f8a4c}.enB{background:#5aa53c}.enC{background:#b7c22a}.enD{background:#e8c21c;color:#222}.enE{background:#e99a1c}
.box{background:var(--sf);border:1px solid var(--ln);border-radius:var(--r);padding:26px;margin:24px 0}.box h3{font-family:var(--disp);font-weight:var(--dw);font-size:1.4rem;margin-bottom:6px}
.ct{width:100%;border-collapse:collapse;margin:14px 0;font-size:.92rem}.ct td,.ct th{padding:10px 0;border-bottom:1px solid var(--ln);text-align:left}.ct td:last-child,.ct th:last-child{text-align:right}.ct th{font-size:.7rem;text-transform:uppercase;letter-spacing:.1em;color:var(--mu)}
.ct tfoot td{font-weight:800;border:0;padding-top:14px}.lnk{font-weight:700;font-size:.86rem;color:var(--accent);border-bottom:1px solid currentColor}
[data-theme=nocturno] .lnk,[data-theme=nordico] .lnk{color:var(--ink)}
.zone{display:grid;grid-template-columns:200px 1fr;gap:22px;align-items:center}.zone img{border-radius:calc(var(--r)*.75);aspect-ratio:4/3;object-fit:cover}.zone p{color:var(--mu);margin:4px 0 10px;font-size:.92rem}
.lpa{position:sticky;top:96px}.enq h3{font-family:var(--disp);font-weight:var(--dw);font-size:1.5rem}
.enq fieldset{border:0;display:grid;gap:6px}.enq legend{font-size:.66rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--mu);margin-bottom:6px}.enq .chk{flex-direction:row;align-items:center;gap:8px}
.agent{display:flex;align-items:center;gap:12px;border-top:1px solid var(--ln);padding-top:14px}.av{width:42px;height:42px;border-radius:50%;background:var(--alt);display:grid;place-items:center;font-weight:800;color:var(--a2)}.agent small{display:block;color:var(--mu);font-size:.76rem}
.sim{padding:60px 0 90px}
.ag{display:grid;grid-template-columns:1fr 340px;gap:56px}.prose p{color:var(--mu);margin-bottom:14px;max-width:68ch}.prose .big,.big{font-size:1.2rem;color:var(--ink);line-height:1.55;max-width:62ch}
.afacts{display:grid;gap:1px;background:var(--ln);border:1px solid var(--ln);border-radius:var(--r);overflow:hidden;align-self:start}.afacts div{background:var(--sf);padding:16px 18px}.afacts dt{font-size:.68rem;color:var(--mu);text-transform:uppercase;letter-spacing:.1em;font-weight:700}.afacts dd{font-weight:600;margin-top:2px}
.more{margin-top:34px;text-align:center}
.gp{padding-bottom:80px}.gp>h1{font-size:clamp(2rem,5vw,3.4rem);max-width:20ch;margin:10px 0 18px}.gpg{display:grid;grid-template-columns:240px 1fr;gap:56px;margin-top:40px}
.toc{position:sticky;top:96px;align-self:start;display:flex;flex-direction:column;gap:2px;border-left:1px solid var(--ln);padding-left:18px}.toc a{font-size:.86rem;color:var(--mu);padding:5px 0}.toc a:hover{color:var(--ink)}
.gs{scroll-margin-top:96px}.cta{background:var(--accent);color:var(--onac);border:0}.cta p{opacity:.85;margin:6px 0 18px}.cta .btn.ac{background:var(--onac);color:var(--accent)}
.ft{border-top:1px solid var(--ln);padding:56px 0 30px;background:var(--alt)}.fti{display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:40px}.fti p{color:var(--mu);font-size:.88rem;margin-top:14px;max-width:40ch}
.ft h4{font-size:.7rem;letter-spacing:.18em;text-transform:uppercase;margin-bottom:12px}.ft a:not(.logo){display:block;color:var(--mu);font-size:.88rem;padding:4px 0}.ft a:hover{color:var(--ink)}
.legal{font-size:.78rem;color:var(--mu);margin-top:40px;padding-top:20px;border-top:1px solid var(--ln)}.legal a{display:inline!important;text-decoration:underline}
.fab{position:fixed;right:16px;bottom:16px;z-index:50;background:#25d366;color:#fff;border-radius:999px;padding:13px 18px;font-weight:700;font-size:.84rem;box-shadow:0 8px 24px rgba(0,0,0,.2);display:flex;align-items:center;gap:8px}.fab .wa{width:18px;height:18px;fill:currentColor;stroke:none}
.tsw{position:fixed;left:16px;bottom:16px;z-index:60}
.tsw-btn{display:flex;align-items:center;gap:10px;background:#0d0d0e;color:#f3efe8;border:0;border-radius:999px;padding:12px 18px;font-weight:700;font-size:.82rem;cursor:pointer;box-shadow:0 10px 30px rgba(0,0,0,.3)}
.tsw-btn .dot{width:14px;height:14px;border-radius:50%;background:conic-gradient(#2f6f8f 0 25%,#c8a56a 0 50%,#2e4a3b 0 75%,#d9d9d4 0)}
.tsw-p{position:absolute;left:0;bottom:56px;width:300px;background:#0d0d0e;color:#f3efe8;border-radius:16px;padding:14px;box-shadow:0 20px 50px rgba(0,0,0,.4);display:grid;gap:6px;opacity:0;transform:translateY(8px);pointer-events:none;transition:opacity .2s,transform .2s}
.tsw.open .tsw-p,.tsw:hover .tsw-p{opacity:1;transform:none;pointer-events:auto}
.tsw-h{font-weight:700;font-size:.9rem;padding:4px 6px 8px}.tsw-h small{display:block;font-weight:400;opacity:.65;font-size:.76rem;margin-top:2px}
.tsw-p button{display:flex;align-items:center;gap:12px;background:transparent;border:1px solid transparent;border-radius:10px;padding:9px 10px;cursor:pointer;text-align:left;color:inherit}
.tsw-p button:hover{background:#1c1c1f}.tsw-p button[aria-pressed=true]{border-color:#e6cf9d;background:#1c1c1f}
.sw{display:flex;flex:none}.sw i{width:18px;height:18px;border-radius:50%;border:2px solid #0d0d0e;margin-left:-6px}.sw i:first-child{margin-left:0}
.tn b{display:block;font-size:.86rem}.tn small{font-size:.74rem;opacity:.65}
@media (max-width:980px){.nav,.langs{display:none}.mnav{display:block}.hda>.btn{display:none}.grid,.areas{grid-template-columns:1fr 1fr}.nbi,.gi,.vi,.ag,.lpg,.gpg{grid-template-columns:1fr;gap:34px}.lpa,.toc{position:static}.toc{display:none}.tri{grid-template-columns:1fr 1fr}.tri div:nth-child(2){border-right:0}.tri div{border-bottom:1px solid var(--ln)}.fti{grid-template-columns:1fr 1fr}.fti>div:first-child{grid-column:1/-1}.dl{grid-template-columns:1fr 1fr}}
@media (max-width:640px){.sec{padding:60px 0}.grid,.areas{grid-template-columns:1fr}.area{aspect-ratio:16/10}.qs{grid-template-columns:1fr 1fr}.qs .btn{grid-column:1/-1;padding:14px}.qs label:nth-child(3){grid-column:1/-1}
.sh{flex-direction:column;align-items:flex-start}.filters label{min-width:calc(50% - 5px)}.lph{flex-direction:column;align-items:flex-start}.lpp{text-align:left}.gm{aspect-ratio:4/3}.th{flex-basis:96px}.feats{columns:1}.zone{grid-template-columns:1fr}.r2{grid-template-columns:1fr}.fti{grid-template-columns:1fr}
.tsw-btn{padding:11px 14px;font-size:.76rem}.fab span{display:none}.fab{padding:13px}.tsw-p{width:min(300px,calc(100vw - 32px))}.hc{padding:90px 22px 40px}.units li{grid-template-columns:1fr auto;}.units li span:last-child{grid-column:1/-1;font-size:.82rem;color:var(--mu)}}
@media (prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
"""

JS = r"""
(function(){
var root=document.documentElement,KEY='pg-re-tema';
function setTheme(t){root.dataset.theme=t;try{localStorage.setItem(KEY,t)}catch(_){}document.querySelectorAll('.tsw-p button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.t===t?'true':'false')})}
var sw=document.getElementById('tsw');
if(sw){var btn=sw.querySelector('.tsw-btn');btn.addEventListener('click',function(){var o=sw.classList.toggle('open');btn.setAttribute('aria-expanded',o)});
sw.querySelectorAll('.tsw-p button').forEach(function(b){b.addEventListener('click',function(){setTheme(b.dataset.t)})});
document.addEventListener('click',function(ev){if(!sw.contains(ev.target)){sw.classList.remove('open');btn.setAttribute('aria-expanded','false')}});
setTheme(root.dataset.theme||'mediterraneo')}
// filters
var grid=document.getElementById('grid');
if(grid){var cards=[].slice.call(grid.querySelectorAll('.card')),order=cards.slice(),filt=document.querySelector('.filters'),st={};
function apply(){var n=0;cards.forEach(function(c){var ok=(!st.area||c.dataset.area===st.area)&&(!st.type||c.dataset.type===st.type)&&(!st.beds||+c.dataset.beds>=+st.beds)&&(!st.price||+c.dataset.price<=+st.price)&&(!st.pool||c.dataset.pool==='1');c.hidden=!ok;if(ok)n++});
document.getElementById('cnt').textContent=n;document.getElementById('empty').hidden=n>0;
var s=filt.querySelector('[data-sort]').value,list=order.slice();if(s)list.sort(function(a,b){return s==='asc'?a.dataset.price-b.dataset.price:b.dataset.price-a.dataset.price});list.forEach(function(c){grid.appendChild(c)})}
function read(scope){scope.querySelectorAll('[data-f]').forEach(function(el){st[el.dataset.f]=el.type==='checkbox'?el.checked:el.value})}
function sync(){filt.querySelectorAll('[data-f]').forEach(function(el){if(el.type==='checkbox')el.checked=!!st.pool;else el.value=st[el.dataset.f]||''})}
filt.addEventListener('change',function(){read(filt);apply()});
filt.querySelector('[data-reset]').addEventListener('click',function(){st={};sync();filt.querySelector('[data-sort]').value='';apply()});
var qs=document.querySelector('.qs');if(qs){qs.querySelector('[data-go]').addEventListener('click',function(){st={};read(qs);sync();apply();document.getElementById('propiedades').scrollIntoView({behavior:'smooth'})})}}
// gallery
var gm=document.getElementById('gmain');
if(gm){document.querySelectorAll('.th').forEach(function(t){t.addEventListener('click',function(){gm.style.opacity=0;setTimeout(function(){gm.removeAttribute('srcset');gm.src=t.dataset.src;gm.alt=t.dataset.alt;gm.style.opacity=1},150);document.querySelectorAll('.th').forEach(function(x){x.classList.toggle('on',x===t)})})})}
// demo forms
document.querySelectorAll('form[data-demo]').forEach(function(f){f.addEventListener('submit',function(ev){ev.preventDefault();var m=f.querySelector('.ok-msg');if(m){m.hidden=false;m.scrollIntoView({block:'nearest',behavior:'smooth'})}})});
})();
"""


def write(path, content):
    p = OUT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")


def main():
    write("re.css", " ".join(CSS.split()))
    write("re.js", JS.strip())
    write("index.html", home())
    for x in L:
        write(f"propiedad/{x['slug']}/index.html", listing(x))
    for k in AREAS:
        write(f"zonas/{k}/index.html", area_page(k))
    write("comprar-en-espana/index.html", guide())
    print("real estate:", 1 + len(L) + len(AREAS) + 1, "pages")


if __name__ == "__main__":
    main()
