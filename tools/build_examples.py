"""Generate the PureGrid example sites into public/ejemplos/<slug>/index.html.

Run:  python3 tools/build_examples.py
Each page is plain HTML + one shared CSS file, no JS framework, so it loads instantly.
"""
import html, json, pathlib, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "public" / "ejemplos"
WA = "34625086391"


def wa(text):
    return f"https://wa.me/{WA}?text={urllib.parse.quote(text)}"


def e(s):
    return html.escape(s, quote=True)


# ---------- logos (inline SVG, currentColor + accent) ----------
LOGOS = {
    "inmobiliaria": lambda a: f'''<svg viewBox="0 0 48 48" class="mk" aria-hidden="true"><rect x="2" y="2" width="44" height="44" fill="none" stroke="currentColor" stroke-width="1.4"/><path d="M10 26 24 13l14 13" fill="none" stroke="{a}" stroke-width="2.2"/><path d="M15 23v14h18V23" fill="none" stroke="currentColor" stroke-width="1.4"/><path d="M21 37v-7h6v7" fill="none" stroke="{a}" stroke-width="1.6"/></svg>''',
    "restaurante": lambda a: f'''<svg viewBox="0 0 48 48" class="mk" aria-hidden="true"><circle cx="24" cy="24" r="22" fill="none" stroke="currentColor" stroke-width="1.4"/><circle cx="24" cy="24" r="17" fill="none" stroke="{a}" stroke-width="1"/><path d="M18 14v8a3 3 0 0 0 6 0v-8M21 14v20M29 14c-3 3-3 9 0 11v9" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>''',
    "cafe": lambda a: f'''<svg viewBox="0 0 48 48" class="mk" aria-hidden="true"><path d="M10 20h22v8a11 11 0 0 1-22 0z" fill="none" stroke="currentColor" stroke-width="2"/><path d="M32 23h3a4 4 0 0 1 0 8h-4" fill="none" stroke="currentColor" stroke-width="2"/><path d="M17 8c-2 3 2 5 0 8M24 8c-2 3 2 5 0 8" fill="none" stroke="{a}" stroke-width="2" stroke-linecap="round"/><path d="M8 42h28" stroke="{a}" stroke-width="2" stroke-linecap="round"/></svg>''',
    "villas": lambda a: f'''<svg viewBox="0 0 48 48" class="mk" aria-hidden="true"><circle cx="24" cy="21" r="8" fill="none" stroke="{a}" stroke-width="2"/><path d="M4 30c5-3 9-3 14 0s9 3 14 0 9-3 12 0M4 37c5-3 9-3 14 0s9 3 14 0 9-3 12 0" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>''',
    "clinica": lambda a: f'''<svg viewBox="0 0 48 48" class="mk" aria-hidden="true"><circle cx="24" cy="24" r="21" fill="none" stroke="currentColor" stroke-width="1.2"/><path d="M24 36c0-9 0-15 8-22-1 10-4 16-8 22zM24 36c0-7-1-12-7-17 0 8 3 13 7 17z" fill="none" stroke="{a}" stroke-width="1.6" stroke-linejoin="round"/></svg>''',
    "charter": lambda a: f'''<svg viewBox="0 0 48 48" class="mk" aria-hidden="true"><path d="M24 6v28M24 8l13 24H24M22 12 11 32h11" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M8 37h32l-4 5H12z" fill="none" stroke="{a}" stroke-width="1.8" stroke-linejoin="round"/></svg>''',
    "reformas": lambda a: f'''<svg viewBox="0 0 48 48" class="mk" aria-hidden="true"><rect x="3" y="3" width="42" height="42" fill="none" stroke="currentColor" stroke-width="1.4"/><path d="M3 17h42M3 31h42M17 3v42M31 3v42" stroke="currentColor" stroke-opacity=".25" stroke-width="1"/><path d="M10 25 24 13l14 12M15 22v15h18V22" fill="none" stroke="{a}" stroke-width="2.4" stroke-linejoin="round"/></svg>''',
}

FONTS = {
    "cormorant": ("Cormorant Garamond", "cormorant-garamond-latin-500-normal.woff2", "cormorant-garamond-latin-500-italic.woff2"),
    "playfair": ("Playfair Display", "playfair-display-latin-500-normal.woff2", "playfair-display-latin-500-italic.woff2"),
    "fraunces": ("Fraunces", "fraunces-latin-500-normal.woff2", None),
    "dmserif": ("DM Serif Display", "dm-serif-display-latin-400-normal.woff2", None),
    "manrope": ("Manrope", "manrope-latin-800-normal.woff2", None),
}

SITES = [
    {
        "slug": "inmobiliaria", "brand": "PureGrid", "sub": "Real Estate", "sector": "Inmobiliaria",
        "font": "dmserif", "bg": "#f7f5f1", "ink": "#121826", "accent": "#b08d57", "soft": "#ece6dc", "dark": "#121826",
        "img": "realestate", "nav": ["Propiedades", "Vender", "Nosotros", "Contacto"],
        "eyebrow": "Inmobiliaria boutique · Moraira y Jávea",
        "title": "Propiedades con vistas al Mediterráneo",
        "lead": "Villas, apartamentos y fincas seleccionadas en la Costa Blanca Norte. Te acompañamos en español, inglés y alemán de la primera visita a la notaría.",
        "cta": "Solicitar visita", "cta2": "Valorar mi propiedad",
        "facts": [("Selección", "Solo propiedades visitadas"), ("Idiomas", "ES · EN · DE"), ("Acompañamiento", "Hasta la notaría")],
        "section_title": "Propiedades destacadas",
        "items_kind": "cards",
        "items": [
            ("Villa moderna con piscina infinita", "Moraira · El Portet", "4 dorm. · 3 baños · 320 m²", "1.950.000 €"),
            ("Apartamento frente al mar", "Jávea · Arenal", "2 dorm. · 2 baños · 95 m²", "485.000 €"),
            ("Finca mediterránea restaurada", "Benissa · Costa", "5 dorm. · 4 baños · 410 m²", "1.290.000 €"),
        ],
        "about_title": "Una forma más tranquila de comprar y vender",
        "about": "Trabajamos con pocas propiedades para dedicarles el tiempo que merecen: fotografía profesional, tours virtuales y compradores cualificados. Si vendes, te damos una valoración honesta en 48 horas.",
        "steps": [("Valoración", "Visitamos tu propiedad y te damos un precio realista."), ("Presentación", "Fotos, vídeo y anuncio en 3 idiomas."), ("Venta", "Filtramos compradores y te acompañamos hasta firmar.")],
        "hours": "Lun–Vie 9:30–18:30 · Sáb con cita",
        "address": "Av. del Mediterráneo, Moraira (Alicante)",
        "wa_cta": "Hablar con un agente",
    },
    {
        "slug": "restaurante", "brand": "PureGrid", "sub": "Restaurante", "sector": "Restaurante",
        "font": "playfair", "bg": "#faf6f0", "ink": "#2a1d17", "accent": "#b5532f", "soft": "#f1e7da", "dark": "#2a1d17",
        "img": "restaurant", "nav": ["Carta", "Reservas", "Nosotros", "Dónde estamos"],
        "eyebrow": "Cocina mediterránea · Frente al mar",
        "title": "Arroces, pescado del día y atardeceres",
        "lead": "Producto de la lonja de Dénia y Moraira, arroces al punto y una terraza para alargar la sobremesa. Abierto todo el año.",
        "cta": "Reservar mesa", "cta2": "Ver la carta",
        "facts": [("Lonja", "Pescado del día"), ("Terraza", "Vistas al mar"), ("Grupos", "Hasta 40 personas")],
        "section_title": "De nuestra carta",
        "items_kind": "menu",
        "items": [
            ("Arroz a banda con alioli", "Para dos personas, mínimo", "36 €"),
            ("Gamba roja de Dénia a la plancha", "Según mercado", "SM"),
            ("Pescado del día a la sal", "Lubina, dorada o corvina", "26 €"),
            ("Ensalada de tomate de la huerta", "AOVE de la Marina Alta y bonito", "14 €"),
            ("Coca de llanda con helado", "Receta de la casa", "8 €"),
        ],
        "about_title": "Una casa de comidas de toda la vida, con vistas",
        "about": "Cocinamos lo que nos trae el mar y la huerta de la zona. Sin prisas, con buen vino local y un servicio que te trata como a uno más.",
        "steps": [("Comidas", "Mar–Dom 13:00–16:00"), ("Cenas", "Mar–Sáb 20:00–23:00"), ("Eventos", "Comuniones, cumpleaños y empresas")],
        "hours": "Martes a domingo · Lunes cerrado",
        "address": "Paseo marítimo, Moraira (Alicante)",
        "wa_cta": "Reservar por WhatsApp",
    },
    {
        "slug": "cafe", "brand": "PureGrid", "sub": "Café", "sector": "Cafetería",
        "font": "fraunces", "bg": "#fbf8f3", "ink": "#3b2a20", "accent": "#c27c4b", "soft": "#f2e9dc", "dark": "#3b2a20",
        "img": "cafe", "nav": ["Carta", "Desayunos", "Nosotros", "Visítanos"],
        "eyebrow": "Café de especialidad · Jávea",
        "title": "Buen café, bollería del día y calma",
        "lead": "Tostamos en pequeños lotes y horneamos cada mañana. Desayunos, brunch y un rincón tranquilo para trabajar con wifi.",
        "cta": "Ver la carta", "cta2": "Cómo llegar",
        "facts": [("Desde las 8:00", "Todos los días"), ("Brunch", "Fines de semana"), ("Wifi", "Mesas para trabajar")],
        "section_title": "Favoritos de la casa",
        "items_kind": "menu",
        "items": [
            ("Flat white", "Leche entera o de avena", "3,20 €"),
            ("Croissant de mantequilla", "Horneado cada mañana", "2,40 €"),
            ("Tostada de aguacate y huevo", "Pan de masa madre", "8,50 €"),
            ("Bowl de yogur y fruta", "Granola de la casa", "6,90 €"),
            ("Tarta de queso", "La de siempre", "4,80 €"),
        ],
        "about_title": "Un sitio para empezar bien el día",
        "about": "Somos un equipo pequeño que cuida cada taza. Productos locales, leche de la zona y opciones veganas y sin gluten. Ven a desayunar, a leer o a quedarte.",
        "steps": [("Para llevar", "Pide por WhatsApp y recoge sin esperar"), ("Encargos", "Tartas y bandejas para eventos"), ("Grano", "Vendemos nuestro café en grano")],
        "hours": "Todos los días 8:00–15:00",
        "address": "Casco antiguo, Jávea (Alicante)",
        "wa_cta": "Hacer un pedido",
    },
    {
        "slug": "villas", "brand": "PureGrid", "sub": "Villas", "sector": "Alquiler vacacional",
        "font": "cormorant", "bg": "#f8f6f2", "ink": "#16303f", "accent": "#c29b62", "soft": "#e9e4da", "dark": "#16303f",
        "img": "villas", "imgsrc": "/img/hero.webp", "nav": ["Villas", "Servicios", "Propietarios", "Contacto"],
        "eyebrow": "Alquiler de villas de lujo · Costa Blanca",
        "title": "Tu villa frente al mar, sin preocupaciones",
        "lead": "Villas seleccionadas con piscina y vistas en Moraira, Jávea y Calpe. Reserva directa, sin comisiones de plataformas y con atención personal en tu idioma.",
        "cta": "Consultar disponibilidad", "cta2": "Soy propietario",
        "facts": [("Reserva directa", "Mejor precio garantizado"), ("Check-in", "En persona, 7 días"), ("Conserjería", "Barco, chef, traslados")],
        "section_title": "Villas destacadas",
        "items_kind": "cards",
        "items": [
            ("Villa Olivo", "Moraira · 8 personas", "Piscina · Vistas al mar · A/C", "desde 2.900 €/sem"),
            ("Casa Brisa", "Jávea · 6 personas", "Piscina climatizada · Barbacoa", "desde 2.100 €/sem"),
            ("Villa Peñón", "Calpe · 10 personas", "Infinity pool · Gimnasio", "desde 4.500 €/sem"),
        ],
        "about_title": "Gestionamos tu villa como si fuera nuestra",
        "about": "Para propietarios: limpieza hotelera, mantenimiento, fotografía, precios dinámicos y atención 24/7 a los huéspedes. Para viajeros: villas revisadas una a una y un equipo local siempre disponible.",
        "steps": [("Elige", "Fechas y villa con disponibilidad en tiempo real"), ("Reserva", "Pago seguro y contrato claro"), ("Disfruta", "Te recibimos y estamos a un mensaje")],
        "hours": "Atención 7 días · ES · EN · NL",
        "address": "Oficina en Moraira (Alicante)",
        "wa_cta": "Consultar fechas",
    },
    {
        "slug": "clinica", "brand": "PureGrid", "sub": "Clinic", "sector": "Belleza y bienestar",
        "font": "cormorant", "bg": "#fbf8f6", "ink": "#2f2a28", "accent": "#a88a7c", "soft": "#f1e9e4", "dark": "#3a3330",
        "img": "clinic", "nav": ["Tratamientos", "Equipo", "Precios", "Cita"],
        "eyebrow": "Medicina estética y bienestar · Calpe",
        "title": "Resultados naturales, en manos expertas",
        "lead": "Tratamientos faciales y corporales con valoración médica previa. Un espacio tranquilo, protocolos personalizados y seguimiento cercano.",
        "cta": "Pedir cita", "cta2": "Ver tratamientos",
        "facts": [("Valoración", "Primera consulta sin coste"), ("Equipo", "Médicos colegiados"), ("Idiomas", "ES · EN · FR")],
        "section_title": "Tratamientos",
        "items_kind": "menu",
        "items": [
            ("Higiene facial profunda", "60 min · Todo tipo de piel", "65 €"),
            ("Mesoterapia facial", "Hidratación y luminosidad", "120 €"),
            ("Peeling médico", "Manchas y textura", "95 €"),
            ("Masaje relajante", "50 min · Aceites naturales", "60 €"),
            ("Bono 4 sesiones faciales", "Ahorra un 15 %", "220 €"),
        ],
        "about_title": "Primero escuchamos, luego tratamos",
        "about": "Cada tratamiento empieza con una valoración: qué quieres conseguir, qué es realista y qué necesita tu piel. Sin presiones y con resultados que se notan pero no se ven.",
        "steps": [("Valoración", "Consulta y diagnóstico de la piel"), ("Plan", "Protocolo y presupuesto cerrado"), ("Seguimiento", "Revisión incluida")],
        "hours": "Lun–Vie 10:00–20:00 · Sáb 10:00–14:00",
        "address": "Centro, Calpe (Alicante)",
        "wa_cta": "Pedir cita",
    },
    {
        "slug": "charter", "brand": "PureGrid", "sub": "Charter", "sector": "Chárter náutico",
        "font": "manrope", "bg": "#f5f8fa", "ink": "#0e2a3b", "accent": "#18a3b5", "soft": "#e3eef3", "dark": "#0e2a3b",
        "img": "charter", "nav": ["Barcos", "Rutas", "Precios", "Reservar"],
        "eyebrow": "Alquiler de barcos · Dénia · Jávea · Moraira",
        "title": "Calas secretas, agua turquesa y un día perfecto",
        "lead": "Salidas de medio día y día completo con patrón, o alquiler sin licencia. Bebidas, snorkel y paddle surf incluidos.",
        "cta": "Reservar salida", "cta2": "Ver rutas",
        "facts": [("Con patrón", "O sin licencia"), ("Incluido", "Snorkel y paddle surf"), ("Salidas", "Abril a octubre")],
        "section_title": "Nuestras salidas",
        "items_kind": "cards",
        "items": [
            ("Ruta Cova Tallada", "Medio día · hasta 8 pers.", "Snorkel en cuevas marinas", "desde 450 €"),
            ("Portitxol y Granadella", "Día completo · hasta 10 pers.", "Calas, baño y comida a bordo", "desde 890 €"),
            ("Atardecer en el Peñón", "2,5 h · hasta 8 pers.", "Cava y aperitivo incluidos", "desde 320 €"),
        ],
        "about_title": "Patrones locales que conocen cada cala",
        "about": "Barcos revisados, seguro a todo riesgo y un equipo que lleva toda la vida navegando la Marina Alta. Te recogemos en puerto y nos ocupamos de todo.",
        "steps": [("Elige", "Ruta, fecha y número de personas"), ("Confirma", "Reserva con señal del 30 %"), ("Navega", "Llega al puerto y zarpamos")],
        "hours": "Salidas diarias de abril a octubre",
        "address": "Puerto deportivo de Dénia (Alicante)",
        "wa_cta": "Consultar disponibilidad",
    },
    {
        "slug": "reformas", "brand": "PureGrid", "sub": "Reformas", "sector": "Reformas y oficios",
        "font": "manrope", "bg": "#f7f6f3", "ink": "#1d1f22", "accent": "#d0692e", "soft": "#ecebe6", "dark": "#1d1f22",
        "img": "trades", "nav": ["Servicios", "Proyectos", "Presupuesto", "Contacto"],
        "eyebrow": "Reformas integrales · Marina Alta",
        "title": "Reformas bien hechas, a tiempo y sin sorpresas",
        "lead": "Cocinas, baños, piscinas y reformas completas en Moraira, Teulada, Benissa y Jávea. Presupuesto cerrado por escrito y un único responsable de obra.",
        "cta": "Pedir presupuesto", "cta2": "Ver servicios",
        "facts": [("Presupuesto", "Gratis en 48 h"), ("Garantía", "2 años por escrito"), ("Equipo propio", "Sin subcontratas")],
        "section_title": "Servicios",
        "items_kind": "menu",
        "items": [
            ("Reforma de cocina", "Diseño, mobiliario e instalación", "desde 8.900 €"),
            ("Reforma de baño", "Plato de ducha, alicatado y sanitarios", "desde 5.400 €"),
            ("Piscinas", "Reparación, gresite y mantenimiento", "Consultar"),
            ("Pintura y fachadas", "Interior y exterior", "Consultar"),
            ("Mantenimiento de villas", "Para propietarios no residentes", "Bonos mensuales"),
        ],
        "about_title": "Un solo interlocutor de principio a fin",
        "about": "Visitamos la obra, te damos un presupuesto detallado y un calendario. Te enviamos fotos del avance por WhatsApp, también si no estás en España.",
        "steps": [("Visita", "Medimos y escuchamos lo que necesitas"), ("Presupuesto", "Cerrado y por partidas"), ("Obra", "Plazos claros y fotos del avance")],
        "hours": "Lun–Vie 8:00–18:00",
        "address": "Teulada-Moraira (Alicante)",
        "wa_cta": "Pedir presupuesto",
    },
]

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--ink);line-height:1.6;-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%;height:auto}
a{color:inherit;text-decoration:none}
.w{max-width:1160px;margin:0 auto;padding:0 22px}
.f{font-family:var(--font),Georgia,serif;font-weight:500;letter-spacing:-.01em;line-height:1.08}
.ey{font-size:.72rem;font-weight:600;letter-spacing:.24em;text-transform:uppercase;color:var(--accent)}
.demo{background:#111;color:#f3efe8;font-size:.78rem;text-align:center;padding:8px 14px}
.demo a{color:#e6cf9d;font-weight:600;text-decoration:underline;text-underline-offset:3px}
header{position:sticky;top:0;z-index:20;background:color-mix(in srgb,var(--bg) 92%,transparent);backdrop-filter:blur(10px);border-bottom:1px solid var(--soft)}
.hd{display:flex;align-items:center;justify-content:space-between;height:68px;gap:16px}
.logo{display:flex;align-items:center;gap:10px;color:var(--ink)}
.mk{width:38px;height:38px;flex:none}
.lt{display:flex;flex-direction:column;line-height:1}
.lt b{font-family:var(--font),Georgia,serif;font-weight:500;font-size:1.15rem;letter-spacing:.14em;text-transform:uppercase}
.lt small{font-size:.62rem;letter-spacing:.32em;text-transform:uppercase;color:var(--accent);margin-top:4px}
nav{display:flex;gap:26px;font-size:.86rem}
nav a{opacity:.8}nav a:hover{opacity:1;color:var(--accent)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;background:var(--ink);color:var(--bg);padding:13px 22px;font-size:.82rem;font-weight:600;letter-spacing:.06em;border-radius:var(--r);transition:transform .2s,opacity .2s}
.btn:hover{transform:translateY(-1px);opacity:.92}
.btn.ac{background:var(--accent);color:#fff}
.btn.ol{background:transparent;color:inherit;border:1px solid currentColor}
.hero{position:relative;min-height:min(86vh,760px);display:flex;align-items:flex-end;color:#fff;overflow:hidden}
.hero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero:after{content:"";position:absolute;inset:0;background:linear-gradient(to top,rgba(0,0,0,.72),rgba(0,0,0,.25) 55%,rgba(0,0,0,.1))}
.hc{position:relative;z-index:1;padding:110px 22px 56px;width:100%}
.hc .ey{color:#fff;opacity:.85}
.hc h1{font-size:clamp(2.3rem,6.4vw,4.6rem);max-width:15ch;margin:14px 0 16px}
.hc p{max-width:560px;font-size:1.06rem;opacity:.9}
.hb{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}
.hb .btn{background:#fff;color:var(--ink)}.hb .btn.ol{background:transparent;color:#fff}
.facts{display:grid;grid-template-columns:repeat(3,1fr);border-bottom:1px solid var(--soft);background:var(--soft)}
.facts div{padding:22px 18px;text-align:center}
.facts b{display:block;font-family:var(--font),Georgia,serif;font-weight:500;font-size:1.15rem}
.facts span{font-size:.8rem;opacity:.7}
section{padding:78px 0}
h2.f{font-size:clamp(1.9rem,4.4vw,3rem);margin:12px 0 34px;max-width:20ch}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.card{background:#fff;border:1px solid var(--soft);border-radius:var(--r);overflow:hidden}
.card .ph{aspect-ratio:4/3;background:var(--soft);overflow:hidden}
.card .ph img{width:100%;height:100%;object-fit:cover}
.card .cb{padding:20px}
.card h3{font-family:var(--font),Georgia,serif;font-weight:500;font-size:1.3rem;line-height:1.2}
.card .loc{font-size:.8rem;color:var(--accent);margin:6px 0 8px;font-weight:600;letter-spacing:.04em}
.card .meta{font-size:.88rem;opacity:.72}
.card .pr{margin-top:14px;padding-top:14px;border-top:1px solid var(--soft);font-weight:700}
.menu{border-top:1px solid var(--ink)}
.mi{display:flex;justify-content:space-between;gap:20px;padding:20px 0;border-bottom:1px solid var(--soft)}
.mi h3{font-family:var(--font),Georgia,serif;font-weight:500;font-size:1.3rem;line-height:1.25}
.mi p{font-size:.88rem;opacity:.7}
.mi b{white-space:nowrap;font-weight:600;color:var(--accent)}
.alt{background:var(--soft)}
.ab{display:grid;grid-template-columns:1.1fr .9fr;gap:56px;align-items:center}
.ab p{font-size:1.05rem;opacity:.82}
.steps{display:grid;gap:0;border-top:1px solid color-mix(in srgb,var(--ink) 25%,transparent)}
.st{display:grid;grid-template-columns:44px 1fr;gap:10px;padding:16px 0;border-bottom:1px solid color-mix(in srgb,var(--ink) 15%,transparent)}
.st i{font-style:normal;font-family:var(--font),Georgia,serif;color:var(--accent);font-size:1.3rem}
.st b{display:block}.st span{font-size:.9rem;opacity:.72}
.ct{background:var(--dark);color:#fff;text-align:center}
.ct h2.f{margin:12px auto 14px}
.ct p{opacity:.75;max-width:520px;margin:0 auto 26px}
.ct .ey{color:color-mix(in srgb,var(--accent) 70%,#fff)}
.ct .btn{background:#fff;color:var(--dark)}
.info{display:flex;justify-content:center;flex-wrap:wrap;gap:10px 28px;margin-top:30px;font-size:.88rem;opacity:.75}
footer{padding:30px 0 90px;font-size:.8rem;opacity:.7;text-align:center}
footer a{text-decoration:underline}
.fab{position:fixed;right:16px;bottom:16px;z-index:30;background:#25d366;color:#fff;border-radius:999px;padding:13px 18px;font-weight:700;font-size:.85rem;box-shadow:0 8px 24px rgba(0,0,0,.18);display:flex;align-items:center;gap:8px}
.fab svg,.btn svg{width:18px;height:18px;flex:none}
@media (max-width:860px){nav{display:none}.cards{grid-template-columns:1fr}.ab{grid-template-columns:1fr;gap:28px}section{padding:58px 0}.hd .btn{padding:10px 14px;font-size:.74rem}}
@media (max-width:520px){.facts b{font-size:.98rem}.facts div{padding:16px 8px}.facts span{font-size:.72rem}.lt b{font-size:1rem}.mk{width:34px;height:34px}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}.btn{transition:none}}
"""

WA_ICON = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.88 11.88 0 0 0 5.68 1.45c6.55 0 11.89-5.34 11.89-11.89S18.6 0 12.05 0zm0 21.79a9.87 9.87 0 0 1-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 0 1-1.51-5.26c0-5.45 4.44-9.88 9.89-9.88s9.88 4.43 9.88 9.88-4.44 9.89-9.89 9.89zm5.42-7.41c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.08-.3-.15-1.26-.46-2.39-1.48-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.6.13-.14.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.03-.52-.07-.15-.67-1.61-.91-2.2-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48s1.06 2.88 1.21 3.07c.15.2 2.1 3.2 5.08 4.49 2.48 1.07 2.99.86 3.53.8.57-.06 1.76-.72 2.01-1.41.25-.7.25-1.29.17-1.41-.07-.13-.27-.2-.57-.35z"/></svg>'


def page(s):
    fam, f1, f2 = FONTS[s["font"]]
    faces = f"@font-face{{font-family:'{fam}';src:url(/ejemplos/fonts/{f1}) format('woff2');font-weight:400 800;font-display:swap}}"
    if f2:
        faces += f"@font-face{{font-family:'{fam}';src:url(/ejemplos/fonts/{f2}) format('woff2');font-style:italic;font-weight:400 800;font-display:swap}}"
    radius = "999px" if s["slug"] in ("cafe",) else ("10px" if s["slug"] in ("charter", "reformas", "clinica") else "2px")
    theme = f":root{{--bg:{s['bg']};--ink:{s['ink']};--accent:{s['accent']};--soft:{s['soft']};--dark:{s['dark']};--font:'{fam}';--r:{radius}}}"
    demo_text = f"Hola Lachlan, he visto el ejemplo de {s['sector'].lower()} de PureGrid y quiero una web así."
    demo = wa(demo_text)
    hero_src = s.get("imgsrc") or f"/ejemplos/img/{s['img']}.webp"
    hero_sm = f"/ejemplos/img/{s['img']}-sm.webp"
    logo_svg = LOGOS[s["slug"]](s["accent"])
    nav = "".join(f'<a href="#s{i}">{e(n)}</a>' for i, n in enumerate(s["nav"]))
    facts = "".join(f"<div><b>{e(a)}</b><span>{e(b)}</span></div>" for a, b in s["facts"])
    if s["items_kind"] == "cards":
        imgs = [hero_sm, f"/ejemplos/img/{s['img']}-sm.webp", hero_sm]
        items = "".join(
            f'<article class="card"><div class="ph"><img src="{imgs[i % 3]}" alt="" loading="lazy" width="640" height="427" style="object-position:{["center","30% center","70% center"][i % 3]}"></div>'
            f'<div class="cb"><h3>{e(t)}</h3><p class="loc">{e(l)}</p><p class="meta">{e(m)}</p><p class="pr">{e(p)}</p></div></article>'
            for i, (t, l, m, p) in enumerate(s["items"])
        )
        items = f'<div class="cards">{items}</div>'
    else:
        items = "".join(f'<div class="mi"><div><h3>{e(t)}</h3><p>{e(d)}</p></div><b>{e(p)}</b></div>' for t, d, p in s["items"])
        items = f'<div class="menu">{items}</div>'
    steps = "".join(f'<div class="st"><i>0{i+1}</i><div><b>{e(a)}</b><span>{e(b)}</span></div></div>' for i, (a, b) in enumerate(s["steps"]))
    title = f"{s['brand']} {s['sub']} · Ejemplo de web para {s['sector'].lower()} | PureGrid"
    desc = f"Ejemplo de web para {s['sector'].lower()} en la Costa Blanca, diseñado por PureGrid. {s['lead']}"
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc[:155])}">
<meta name="robots" content="index,follow">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" as="font" type="font/woff2" href="/ejemplos/fonts/{f1}" crossorigin>
<link rel="preload" as="image" href="{hero_src}">
<link rel="stylesheet" href="/ejemplos/ex.css">
<style>{faces}{theme}</style>
</head>
<body>
<div class="demo">Ejemplo de web creado por <a href="/">PureGrid</a> · Negocio ficticio · <a href="{e(demo)}" target="_blank" rel="noopener">Quiero una web así</a></div>
<header><div class="w hd">
<a href="#" class="logo" aria-label="{e(s['brand'])} {e(s['sub'])}">{logo_svg}<span class="lt"><b>{e(s['brand'])}</b><small>{e(s['sub'])}</small></span></a>
<nav>{nav}</nav>
<a class="btn ac" href="{e(demo)}" target="_blank" rel="noopener">{e(s['cta'])}</a>
</div></header>
<main>
<section class="hero" style="padding:0"><img src="{hero_src}" srcset="{hero_sm} 640w, {hero_src} 1024w" sizes="100vw" alt="" width="1024" height="683" fetchpriority="high">
<div class="w hc"><p class="ey">{e(s['eyebrow'])}</p><h1 class="f">{e(s['title'])}</h1><p>{e(s['lead'])}</p>
<div class="hb"><a class="btn" href="{e(demo)}" target="_blank" rel="noopener">{e(s['cta'])}</a><a class="btn ol" href="#s0">{e(s['cta2'])}</a></div></div></section>
<div class="facts">{facts}</div>
<section id="s0"><div class="w"><p class="ey">{e(s['nav'][0])}</p><h2 class="f">{e(s['section_title'])}</h2>{items}</div></section>
<section id="s2" class="alt"><div class="w ab"><div><p class="ey">{e(s['nav'][2])}</p><h2 class="f">{e(s['about_title'])}</h2><p>{e(s['about'])}</p></div><div class="steps" id="s1">{steps}</div></div></section>
<section id="s3" class="ct"><div class="w"><p class="ey">{e(s['nav'][3])}</p><h2 class="f">{e(s['wa_cta'])}</h2><p>{e(s['about'][:0])}Escríbenos y te respondemos enseguida.</p>
<a class="btn" href="{e(demo)}" target="_blank" rel="noopener">{WA_ICON} {e(s['wa_cta'])}</a>
<div class="info"><span>{e(s['hours'])}</span><span>{e(s['address'])}</span></div></div></section>
</main>
<footer class="w">© {e(s['brand'])} {e(s['sub'])} — negocio ficticio. Web de ejemplo diseñada por <a href="/">PureGrid</a> · <a href="/#ejemplos">Ver más ejemplos</a></footer>
<a class="fab" href="{e(demo)}" target="_blank" rel="noopener">{WA_ICON} Quiero una web así</a>
</body>
</html>
"""


CUSTOM = {"inmobiliaria", "restaurante", "cafe", "clinica", "charter", "villas"}  # built by its own script (tools/build_realestate.py)


def main():
    (OUT).mkdir(parents=True, exist_ok=True)
    (OUT / "ex.css").write_text(" ".join(CSS.split()), encoding="utf-8")
    meta = []
    for s in SITES:
        d = OUT / s["slug"]
        d.mkdir(exist_ok=True)
        if s["slug"] not in CUSTOM:
            (d / "index.html").write_text(page(s), encoding="utf-8")
        meta.append({"slug": s["slug"], "sector": s["sector"], "brand": f"{s['brand']} {s['sub']}", "title": s["title"], "accent": s["accent"]})
    (ROOT / "src" / "examples.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print("built", len(SITES), "examples")


if __name__ == "__main__":
    main()
