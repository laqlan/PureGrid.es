"""PureGrid Charter example: skippered trips / no-licence hire / yacht charter / water sports.

Output: public/ejemplos/charter/index.html (+ ch.css, ch.js)
Run:    python3 tools/build_charter.py
Features: availability calendar with live price, interactive route map, extras calculator,
live sea conditions (Open-Meteo, falls back to sample data).
"""
import html, json, pathlib, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "public" / "ejemplos" / "charter"
BASE = "/ejemplos/charter"
e = lambda s: html.escape(str(s), quote=True)
DEMO_WA = "https://wa.me/34625086391?text=" + urllib.parse.quote("Hola Lachlan, he visto el ejemplo de chárter náutico de PureGrid y quiero una web así.")

# map stops (x, y on a 600x340 canvas; land on the left/bottom, sea top-right)
STOPS = {
    "denia": ("Dénia", 118, 58, "Puerto deportivo y castillo. Salida de muchas rutas."),
    "rotes": ("Les Rotes", 172, 78, "Fondos rocosos y agua cristalina, reserva marina."),
    "cova": ("Cova Tallada", 228, 92, "Cueva marina excavada en la roca. Snorkel y baño."),
    "sanantonio": ("Cabo de San Antonio", 262, 112, "Acantilados de 160 m y faro."),
    "javea": ("Puerto de Jávea", 246, 160, "Puerto pesquero y paseo marítimo."),
    "portitxol": ("Isla del Portitxol", 300, 196, "Cala de cantos con la isla enfrente."),
    "nao": ("Cabo de la Nao", 334, 214, "El punto más oriental de la costa."),
    "granadella": ("Cala Granadella", 292, 240, "Una de las calas más bonitas del Mediterráneo."),
    "moraira": ("Moraira", 222, 278, "Puerto deportivo y castillo junto a la playa."),
    "penon": ("Peñón de Ifach", 128, 312, "Roca de 332 m, símbolo de Calpe."),
}
LAND = "M0 0 L0 40 Q60 48 118 55 Q150 66 172 76 Q205 86 230 90 Q252 98 263 109 Q250 128 244 150 Q248 168 262 176 Q285 186 300 194 Q322 202 336 212 Q322 230 302 244 Q280 256 258 264 Q238 272 222 276 Q196 284 170 292 Q150 300 140 304 Q132 300 124 304 Q122 316 132 322 Q112 326 90 330 Q40 336 0 338 L0 340 L0 0 Z"

C = [
    dict(key="excursiones", sub="Charter", label="Excursiones con patrón", hint="Medio día, día completo, atardecer",
         sw=["#f4f8fa", "#0e2a3b", "#18a3b5"], hero="split", place="Puerto deportivo de Dénia", port="denia", lat=38.84, lon=0.16,
         ey="Excursiones en barco con patrón · Dénia",
         h1="Calas escondidas, agua turquesa y nadie más",
         lead="Salidas privadas con patrón local de medio día, día completo o al atardecer. Snorkel, paddle surf y bebidas incluidos.",
         season=[4, 5, 6, 7, 8, 9, 10], high=[7, 8], per="grupo", max=10, maxl="Hasta 10 personas",
         opts=[dict(n="Ruta Cova Tallada", d="Medio día · 4 h", p=450, r=["denia", "rotes", "cova", "sanantonio", "denia"]),
               dict(n="Granadella y Portitxol", d="Día completo · 8 h", p=890, r=["denia", "cova", "sanantonio", "portitxol", "nao", "granadella", "nao", "denia"]),
               dict(n="Atardecer en Les Rotes", d="2 h 30 min", p=320, r=["denia", "rotes", "cova", "denia"])],
         extras=[("Paella a bordo", 18, "pers"), ("Cava y fruta", 45, "fijo"), ("Paddle surf extra", 30, "fijo"), ("Fotógrafo a bordo", 120, "fijo")],
         thr=(14, 1.0, 20, 1.6), inc=["Patrón profesional", "Combustible", "Snorkel y paddle surf", "Agua, refrescos y cerveza", "Seguro a todo riesgo"]),
    dict(key="sinlicencia", sub="Rent a Boat", label="Alquiler sin licencia", hint="Barcos pequeños por horas",
         sw=["#fffaf0", "#1b3a5c", "#ff7a45"], hero="illus", place="Puerto de Moraira", port="moraira", lat=38.68, lon=0.14,
         ey="Alquiler de barcos sin licencia · Moraira",
         h1="Tu barco, tu ritmo. Sin licencia.",
         lead="Barcos de 15 CV para hasta 5 personas. Te explicamos todo en 15 minutos y sales a descubrir las calas a tu aire.",
         season=[4, 5, 6, 7, 8, 9, 10], high=[7, 8], per="barco", max=5, maxl="Hasta 5 personas",
         opts=[dict(n="2 horas", d="Ideal para una cala cercana", p=120, r=["moraira", "granadella", "moraira"]),
               dict(n="4 horas", d="Mañana o tarde", p=190, r=["moraira", "granadella", "portitxol", "granadella", "moraira"]),
               dict(n="Día completo", d="10:00 – 18:00", p=280, r=["moraira", "granadella", "portitxol", "granadella", "moraira"])],
         extras=[("Nevera con bebidas", 25, "fijo"), ("Paddle surf", 20, "fijo"), ("Kit de snorkel", 6, "pers"), ("Seguro sin fianza", 25, "fijo")],
         thr=(10, 0.6, 14, 1.0), zone=True, inc=["Formación de 15 min", "Seguro básico", "Chalecos y ancla", "GPS con calas marcadas", "Fianza 300 € (devolvible)"]),
    dict(key="yate", sub="Yachts", label="Chárter de yate de lujo", hint="Tripulado, días o semanas",
         sw=["#0b1218", "#c9a86a", "#eef2f3"], hero="full", place="Marina de Dénia y Jávea", port="javea", lat=38.79, lon=0.22,
         ey="Chárter de yates con tripulación · Costa Blanca",
         h1="Un yate, una tripulación y todo el Mediterráneo",
         lead="Yates de 15 a 25 metros con patrón y marinero. Días, fines de semana o semanas completas hacia Ibiza y Formentera.",
         season=list(range(1, 13)), high=[6, 7, 8], per="yate", max=12, maxl="12 a bordo · 6 para dormir",
         opts=[dict(n="Día completo", d="Sunseeker 55 · 9 h", p=2900, r=["javea", "portitxol", "nao", "granadella", "moraira", "penon", "moraira", "javea"]),
               dict(n="Fin de semana", d="2 días · noche fondeado", p=5200, r=["javea", "sanantonio", "cova", "denia", "rotes", "cova", "sanantonio", "javea"]),
               dict(n="Semana a Ibiza", d="7 días · consultar ruta", p=16500, r=["javea", "nao"])],
         extras=[("Chef privado", 350, "fijo"), ("Catering mediterráneo", 55, "pers"), ("Juguetes de agua (seabob)", 150, "fijo"), ("Traslado desde el hotel", 90, "fijo")],
         thr=(18, 1.5, 25, 2.5), inc=["Patrón y marinero", "Toallas y amenities", "Snorkel y paddle surf", "Wifi a bordo", "Combustible (4 h de navegación)"]),
    dict(key="actividades", sub="Water Sports", label="Actividades acuáticas", hint="Kayak, paddle, moto, snorkel",
         sw=["#f2fbf8", "#0f3d3e", "#ffd23f"], hero="illus2", place="Playa del Arenal, Jávea", port="javea", lat=38.78, lon=0.20,
         ey="Kayak · Paddle surf · Moto de agua · Snorkel · Jávea",
         h1="Mójate. Hay mucho mar por descubrir.",
         lead="Excursiones guiadas en kayak a las cuevas, paddle surf al amanecer, motos de agua y snorkel en la reserva marina. Para todos los niveles.",
         season=[5, 6, 7, 8, 9, 10], high=[7, 8], per="persona", max=12, maxl="Grupos de hasta 12",
         opts=[dict(n="Kayak a las cuevas", d="Guiado · 2 h 30 min", p=35, r=["javea", "sanantonio", "javea"]),
               dict(n="Snorkel en el Portitxol", d="Guiado · 2 h", p=30, r=["javea", "portitxol", "javea"]),
               dict(n="Moto de agua", d="Excursión · 30 min", p=90, r=["javea", "portitxol", "nao", "javea"], unit="moto"),
               dict(n="Paddle surf", d="Alquiler · 1 h", p=15, r=["javea", "javea"])],
         extras=[("Fotos con GoPro", 20, "fijo"), ("Neopreno", 5, "pers"), ("Bebida y fruta", 4, "pers"), ("Recogida en el hotel", 30, "fijo")],
         thr=(12, 0.7, 16, 1.0), inc=["Monitor titulado", "Material y chalecos", "Seguro de accidentes", "Taquillas y duchas", "Apto desde 8 años"]),
]

LOGOS = {
    "excursiones": '<path d="M24 8v24M24 10l11 20H24M22 14 12 30h10"/><path d="M8 35h32l-4 5H12z"/>',
    "sinlicencia": '<path d="M10 30h28l-4 7H14z"/><path d="M18 30v-7h10l4 7"/><path d="M8 41c4-2 8-2 12 0s8 2 12 0 6-2 8 0"/>',
    "yate": '<path d="M8 32h32l-5 6H13z"/><path d="M14 32l4-8h14l6 8M20 24l3-5h8l3 5"/>',
    "actividades": '<path d="M10 34c4-3 8-3 12 0s8 3 12 0 6-2 6-2"/><path d="M16 26 32 14M30 12l4 4-3 3-4-4zM14 28l3-3"/>',
}
WA_ICON = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" class="wa"><path d="M12.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.88 11.88 0 0 0 5.68 1.45c6.55 0 11.89-5.34 11.89-11.89S18.6 0 12.05 0zm5.42 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.08-.3-.15-1.26-.46-2.39-1.48-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.6.13-.14.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.03-.52-.07-.15-.67-1.61-.91-2.2-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48s1.06 2.88 1.21 3.07c.15.2 2.1 3.2 5.08 4.49 2.48 1.07 2.99.86 3.53.8.57-.06 1.76-.72 2.01-1.41.25-.7.25-1.29.17-1.41-.07-.13-.27-.2-.57-.35z"/></svg>'


def logo(k):
    return f'<svg viewBox="0 0 48 48" class="mk" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{LOGOS[k]}</g></svg>'


def eur(v):
    return f"{v:,.0f}".replace(",", ".") + " €"


def hero(c, first):
    h1 = f'<p class="ey">{e(c["ey"])}</p><h1 class="d">{e(c["h1"])}</h1><p class="lead">{e(c["lead"])}</p><div class="hb"><a class="btn ac" href="#{c["key"]}-reservar">Ver disponibilidad</a><a class="btn ol" href="#{c["key"]}-rutas">Ver rutas</a></div>'
    lz = "" if first else ' loading="lazy"'
    img = f'<img src="/ejemplos/img/charter.webp" srcset="/ejemplos/img/charter-sm.webp 640w, /ejemplos/img/charter.webp 1024w" sizes="(max-width:900px) 100vw, 55vw" alt="Barco fondeado en una cala de agua turquesa" width="1024" height="683"{lz}{" fetchpriority=high" if first else ""}>'
    if c["hero"] == "full":
        return f'<section class="hero full">{img}<div class="w hc">{h1}</div></section>'
    if c["hero"] == "split":
        return f'<section class="hero split"><div class="w hs"><div>{h1}</div><div class="hframe">{img}<span class="sticker">Salidas diarias<br><b>abr – oct</b></span></div></div></section>'
    if c["hero"] == "illus":
        art = '<svg viewBox="0 0 400 300" class="art" aria-hidden="true"><circle cx="310" cy="70" r="38" fill="var(--a2)" opacity=".9"/><path d="M0 190 Q50 175 100 190 T200 190 T300 190 T400 190 V300 H0Z" fill="var(--a3)"/><path d="M0 215 Q50 200 100 215 T200 215 T300 215 T400 215 V300 H0Z" fill="var(--ink)" opacity=".85"/><g transform="translate(120 140)"><path d="M0 40h150l-22 26H18z" fill="#fff" stroke="var(--ink)" stroke-width="4" stroke-linejoin="round"/><path d="M40 40V18h52l20 22" fill="var(--accent)" stroke="var(--ink)" stroke-width="4" stroke-linejoin="round"/><circle cx="62" cy="10" r="8" fill="var(--ink)"/><path d="M150 50l14-4" stroke="var(--ink)" stroke-width="4" stroke-linecap="round"/></g><path d="M60 250 q20-10 40 0 M250 260 q20-10 40 0" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round" opacity=".7"/></svg>'
        return f'<section class="hero illus"><div class="w hs"><div>{h1}<ul class="badges"><li>Sin licencia</li><li>Hasta 5 personas</li><li>Desde 120 €</li></ul></div>{art}</div></section>'
    art = '<svg viewBox="0 0 400 300" class="art" aria-hidden="true"><circle cx="300" cy="80" r="46" fill="var(--a2)"/><path d="M0 170 Q60 150 120 170 T240 170 T360 170 T400 165 V300 H0Z" fill="var(--a3)"/><path d="M0 205 Q60 188 120 205 T240 205 T360 205 T400 200 V300 H0Z" fill="var(--ink)"/><g transform="translate(150 98)"><circle cx="40" cy="0" r="11" fill="var(--ink)"/><path d="M40 12 36 52M36 52 24 70M36 52 50 70M38 24 62 36M38 24 20 40" stroke="var(--ink)" stroke-width="7" stroke-linecap="round"/><path d="M68 -10 46 82" stroke="var(--accent)" stroke-width="5" stroke-linecap="round"/><path d="M0 72h96l-10 8H8z" fill="var(--accent)"/></g><path d="M40 250 q20-10 40 0 M290 245 q20-10 40 0" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round" opacity=".7"/></svg>'
    return f'<section class="hero illus"><div class="w hs"><div>{h1}<ul class="badges"><li>Todos los niveles</li><li>Monitores titulados</li><li>Desde 15 €</li></ul></div>{art}</div></section>'


def concept(c, first):
    k = c["key"]
    unit = {"grupo": "por barco", "barco": "por barco", "yate": "por yate", "persona": "por persona"}[c["per"]]
    opts = "".join(f'<label class="opt"><input type="radio" name="{k}-o" value="{i}"{" checked" if i == 0 else ""}><span><b>{e(o["n"])}</b><small>{e(o["d"])}</small></span><em>desde {eur(o["p"])}<small>{"por moto" if o.get("unit") == "moto" else unit}</small></em></label>' for i, o in enumerate(c["opts"]))
    routes = "".join(f'<button type="button" class="rt{" on" if i == 0 else ""}" data-i="{i}">{e(o["n"])}</button>' for i, o in enumerate(c["opts"]))
    extras = "".join(f'<label class="ex"><input type="checkbox" data-p="{p}" data-u="{u}"><span>{e(n)}</span><b>+{p} €{" /pers." if u == "pers" else ""}</b></label>' for n, p, u in c["extras"])
    inc = "".join(f"<li>{e(x)}</li>" for x in c["inc"])
    stops = "".join(f'<g class="st" data-s="{sid}" tabindex="0" role="button" aria-label="{e(n)}"><circle cx="{x}" cy="{y}" r="5"/><text x="{x + 9}" y="{y - 7}">{e(n)}</text></g>' for sid, (n, x, y, _) in STOPS.items())
    zone = f'<circle cx="{STOPS["moraira"][1]}" cy="{STOPS["moraira"][2]}" r="95" class="zone"/>' if c.get("zone") else ""
    cfg = e(json.dumps({"opts": c["opts"], "season": c["season"], "high": c["high"], "per": c["per"], "max": c["max"], "thr": c["thr"], "lat": c["lat"], "lon": c["lon"],
                        "stops": {s: [v[0], v[1], v[2], v[3]] for s, v in STOPS.items()}, "port": c["port"]}, ensure_ascii=False))
    ppl = "".join(f'<option{" selected" if i == min(4, c["max"]) else ""}>{i}</option>' for i in range(1, c["max"] + 1))
    return f"""<div class="cx" data-c="{k}" data-cfg="{cfg}"{"" if first else " hidden"}>
<header class="hd"><div class="w hdi"><a href="#" class="logo">{logo(k)}<span class="lt"><b>PureGrid</b><small>{e(c['sub'])}</small></span></a>
<nav class="nav"><a href="#{k}-rutas">Rutas</a><a href="#{k}-mar">Estado del mar</a><a href="#{k}-reservar">Reservar</a></nav>
<a class="btn ac sm" href="#{k}-reservar">Reservar</a></div></header>
{hero(c, first)}
<section class="sec sea" id="{k}-mar"><div class="w seai">
<div><p class="ey">Estado del mar · ahora</p><h2 class="d">¿Salimos hoy?</h2><p class="sub">Datos de viento y oleaje en tiempo real frente a {e(STOPS[c['port']][0])}. Si el mar no acompaña, te cambiamos la fecha o te devolvemos el dinero.</p></div>
<div class="wx"><div class="light"><span class="dot"></span><div><b class="lt-t">Comprobando el mar…</b><small class="lt-s"></small></div></div>
<dl><div><dt>Viento</dt><dd class="w-wind">–</dd></div><div><dt>Rachas</dt><dd class="w-gust">–</dd></div><div><dt>Dirección</dt><dd class="w-dir">–</dd></div><div><dt>Olas</dt><dd class="w-wave">–</dd></div></dl>
<p class="src muted"></p></div></div></section>

<section class="sec" id="{k}-rutas"><div class="w">
<div class="sh"><div><p class="ey">Rutas</p><h2 class="d">Por dónde navegamos</h2></div><div class="rts">{routes}</div></div>
<div class="mapw"><svg viewBox="0 0 600 340" class="map" role="img" aria-label="Mapa de la costa de la Marina Alta">
<rect width="600" height="340" class="seab"/><g class="grid">{''.join(f'<path d="M{x} 0V340"/>' for x in range(50, 600, 50))}{''.join(f'<path d="M0 {y}H600"/>' for y in range(50, 340, 50))}</g>
{zone}<path d="{LAND}" class="land"/><path class="route" d=""/><g class="boat"><circle r="7"/></g>{stops}
<text x="560" y="40" class="nmark">N</text><path d="M560 46v18M555 52l5-6 5 6" class="nm"/></svg>
<aside class="minfo"><p class="ey">Parada</p><h3 class="mi-n">Elige un punto del mapa</h3><p class="mi-d muted">Toca cualquier punto para ver qué hay allí.</p><ol class="mi-r"></ol>{'<p class="muted zn">La zona sombreada es el área permitida para barcos sin licencia (2 millas desde el puerto).</p>' if c.get('zone') else ''}</aside></div>
</div></section>

<section class="sec bk" id="{k}-reservar"><div class="w bi">
<div class="bl"><p class="ey">Disponibilidad y precio</p><h2 class="d">Elige, mira el precio y reserva</h2>
<div class="opts">{opts}</div>
<div class="cal"><div class="cal-h"><button type="button" class="prev" aria-label="Mes anterior">‹</button><b class="cal-m"></b><button type="button" class="next" aria-label="Mes siguiente">›</button></div>
<div class="cal-g"></div><p class="leg"><span class="l1"></span>Libre<span class="l2"></span>Últimas plazas<span class="l3"></span>Completo<span class="l4"></span>Fuera de temporada</p></div>
<div class="r2"><label><span>Personas · {e(c['maxl'])}</span><select class="ppl">{ppl}</select></label><label class="qtyw" hidden><span>Motos</span><select class="qty">{''.join(f'<option>{i}</option>' for i in range(1, 7))}</select></label></div>
<div><span class="lbl">Extras</span><div class="exs">{extras}</div></div>
<ul class="inc"><li class="ih">Incluido</li>{inc}</ul></div>
<aside class="sum"><h3>Tu reserva</h3><dl class="sl"></dl><p class="tot"><span>Total</span><b>–</b></p><p class="dep muted"></p>
<label><span>Nombre</span><input class="nm-i" autocomplete="name"></label><label><span>Teléfono / WhatsApp</span><input class="tel-i" type="tel" autocomplete="tel"></label>
<button type="button" class="btn ac go" disabled>Elige una fecha</button>
<div class="ok" hidden><p class="ck">✓</p><p class="okt"></p><p class="muted"><b>Esto es una web de ejemplo:</b> en tu web real el cliente pagaría la señal online y la fecha quedaría bloqueada en tu calendario.</p></div></aside>
</div></section>
<section class="sec info"><div class="w ii"><div><p class="ey">Dónde salimos</p><h2 class="d">{e(c['place'])}</h2></div><p class="muted">Temporada: {"todo el año" if len(c['season']) == 12 else "abril a octubre" if c['season'][0] == 4 else "mayo a octubre"}</p></div></section>
<footer class="ft"><div class="w"><a href="#" class="logo">{logo(k)}<span class="lt"><b>PureGrid</b><small>{e(c['sub'])}</small></span></a>
<p>© PureGrid {e(c['sub'])} — negocio ficticio. Web de ejemplo diseñada por <a href="/">PureGrid</a> · <a href="/#ejemplos">Ver más ejemplos</a></p></div></footer>
</div>"""


CSS = r"""
@font-face{font-family:Manrope;src:url(/ejemplos/fonts/manrope-latin-400-normal.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:Manrope;src:url(/ejemplos/fonts/manrope-latin-600-normal.woff2) format("woff2");font-weight:600 700;font-display:swap}
@font-face{font-family:Manrope;src:url(/ejemplos/fonts/manrope-latin-800-normal.woff2) format("woff2");font-weight:800;font-display:swap}
@font-face{font-family:"Cormorant Garamond";src:url(/ejemplos/fonts/cormorant-garamond-latin-500-normal.woff2) format("woff2");font-weight:500;font-display:swap}
@font-face{font-family:Fraunces;src:url(/ejemplos/fonts/fraunces-latin-500-normal.woff2) format("woff2");font-weight:500;font-display:swap}
:root,[data-c=excursiones]{--bg:#f4f8fa;--sf:#fff;--alt:#e6f0f3;--ink:#0e2a3b;--mu:#557080;--ln:#d6e3e8;--accent:#18a3b5;--a2:#0e2a3b;--a3:#7fd3dc;--onac:#fff;--sea:#cfeaf0;--landc:#efe7d8;--disp:Manrope,system-ui,sans-serif;--dw:800;--dls:-.035em;--r:14px;--rb:10px}
[data-c=sinlicencia]{--bg:#fffaf0;--sf:#fff;--alt:#fdf0dc;--ink:#1b3a5c;--mu:#5e6f82;--ln:#efe2c9;--accent:#ff7a45;--a2:#ffc93c;--a3:#4fb3d9;--onac:#fff;--sea:#d6eef8;--landc:#f6e7c8;--disp:Fraunces,Georgia,serif;--dw:500;--dls:-.02em;--r:22px;--rb:999px}
[data-c=yate]{--bg:#0b1218;--sf:#121c24;--alt:#0f1820;--ink:#eef2f3;--mu:#93a2ac;--ln:#22313c;--accent:#c9a86a;--a2:#c9a86a;--a3:#2b4a5e;--onac:#0b1218;--sea:#10202b;--landc:#1c2a33;--disp:"Cormorant Garamond",Georgia,serif;--dw:500;--dls:0;--r:0px;--rb:0px;color-scheme:dark}
[data-c=actividades]{--bg:#f2fbf8;--sf:#fff;--alt:#dff4ee;--ink:#0f3d3e;--mu:#4f6f6d;--ln:#cfe9e1;--accent:#00a37a;--a2:#ffd23f;--a3:#4cc9c0;--onac:#fff;--sea:#c9efe8;--landc:#f3ead2;--disp:Manrope,system-ui,sans-serif;--dw:800;--dls:-.04em;--r:20px;--rb:999px}
*{box-sizing:border-box;margin:0;padding:0}html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{font-family:Manrope,system-ui,sans-serif;background:var(--bg);color:var(--ink);line-height:1.6;-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%;height:auto}a{color:inherit;text-decoration:none}button,input,select{font:inherit;color:inherit}[hidden]{display:none!important}
.w{max-width:1180px;margin:0 auto;padding:0 22px}
.d{font-family:var(--disp);font-weight:var(--dw);letter-spacing:var(--dls);line-height:1.04}[data-c=yate] .d{font-weight:500}
.ey{font-size:.7rem;font-weight:700;letter-spacing:.22em;text-transform:uppercase;color:var(--accent)}[data-c=actividades] .ey{color:var(--ink)}
.muted{color:var(--mu);font-size:.86rem}.sub{color:var(--mu);margin-top:12px;max-width:520px}
.demo{background:#0b0b0b;color:#eee7dc;font-size:.76rem;text-align:center;padding:7px 14px}.demo a{color:#e6cf9d;font-weight:700;text-decoration:underline}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;background:var(--ink);color:var(--bg);padding:14px 24px;font-size:.84rem;font-weight:700;border-radius:var(--rb);border:1px solid transparent;cursor:pointer;transition:transform .2s}
.btn:hover{transform:translateY(-1px)}.btn.ac{background:var(--accent);color:var(--onac)}.btn.ol{background:transparent;color:var(--ink);border-color:currentColor}.btn.sm{padding:9px 16px;font-size:.78rem}.btn:disabled{opacity:.45;cursor:not-allowed;transform:none}
.hd{position:sticky;top:0;z-index:40;background:color-mix(in srgb,var(--bg) 90%,transparent);backdrop-filter:blur(12px);border-bottom:1px solid var(--ln)}
.hdi{display:flex;align-items:center;justify-content:space-between;gap:20px;height:70px}
.logo{display:flex;align-items:center;gap:10px}.mk{width:40px;height:40px;flex:none;color:var(--accent)}
.lt{display:flex;flex-direction:column;line-height:1}.lt b{font-family:var(--disp);font-weight:var(--dw);font-size:1.12rem;letter-spacing:.14em;text-transform:uppercase}.lt small{font-size:.6rem;font-weight:700;letter-spacing:.3em;text-transform:uppercase;color:var(--accent);margin-top:4px}
.nav{display:flex;gap:26px;font-size:.86rem;font-weight:600}.nav a{color:var(--mu)}.nav a:hover{color:var(--ink)}
.hero h1{font-size:clamp(2.4rem,6vw,4.6rem);margin:14px 0 16px;max-width:15ch}.lead{max-width:540px;font-size:1.06rem;color:var(--mu)}.hb{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}
.hero.full{position:relative;min-height:min(88vh,780px);display:flex;align-items:flex-end;color:#fff;overflow:hidden}.hero.full>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero.full:after{content:"";position:absolute;inset:0;background:linear-gradient(to top,rgba(5,10,14,.9),rgba(5,10,14,.25) 60%,rgba(5,10,14,.35))}.hero.full .hc{position:relative;z-index:1;padding:120px 22px 64px;width:100%}
.hero.full .lead{color:#fff;opacity:.85}.hero.full .btn.ol{color:#fff}.hero.full h1{font-size:clamp(2.8rem,7vw,5.6rem)}
.hs{display:grid;grid-template-columns:1fr 1.1fr;gap:56px;align-items:center;padding:56px 22px 64px}
.hframe{position:relative;border-radius:var(--r);overflow:hidden;aspect-ratio:4/3.4}.hframe img{width:100%;height:100%;object-fit:cover}
.sticker{position:absolute;right:18px;top:18px;background:var(--accent);color:#fff;border-radius:50%;width:110px;height:110px;display:grid;place-content:center;text-align:center;font-size:.74rem;line-height:1.3;transform:rotate(8deg)}.sticker b{font-size:1rem}
.art{width:100%;height:auto}.badges{list-style:none;display:flex;flex-wrap:wrap;gap:8px;margin-top:26px}.badges li{background:var(--sf);border:1.5px solid var(--ink);border-radius:999px;padding:6px 14px;font-weight:700;font-size:.8rem}
[data-c=sinlicencia] .hero,[data-c=actividades] .hero{background:var(--alt)}
.sec{padding:76px 0}h2.d{font-size:clamp(1.9rem,4.4vw,3rem);margin-top:10px}
.sea{border-bottom:1px solid var(--ln)}.seai{display:grid;grid-template-columns:1fr 1.1fr;gap:56px;align-items:center}
.wx{background:var(--sf);border:1px solid var(--ln);border-radius:var(--r);padding:26px}
.light{display:flex;align-items:center;gap:14px;margin-bottom:18px}.light .dot{width:22px;height:22px;border-radius:50%;background:#bbb;flex:none;box-shadow:0 0 0 6px rgba(0,0,0,.05)}
.light.g .dot{background:#22a55b;box-shadow:0 0 0 6px rgba(34,165,91,.18)}.light.a .dot{background:#f0a020;box-shadow:0 0 0 6px rgba(240,160,32,.2)}.light.r .dot{background:#d9452b;box-shadow:0 0 0 6px rgba(217,69,43,.2)}
.light b{display:block;font-size:1.1rem}.light small{color:var(--mu)}
.wx dl{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:var(--ln);border:1px solid var(--ln);border-radius:calc(var(--r)*.6);overflow:hidden}.wx dl div{background:var(--bg);padding:12px}
.wx dt{font-size:.64rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--mu)}.wx dd{font-weight:800;font-size:1.1rem}.src{margin-top:10px;font-size:.74rem}
.sh{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;margin-bottom:26px;flex-wrap:wrap}
.rts{display:flex;flex-wrap:wrap;gap:8px}.rt{border:1px solid var(--ln);background:var(--sf);border-radius:var(--rb);padding:8px 14px;font-weight:700;font-size:.82rem;cursor:pointer}.rt.on{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.mapw{display:grid;grid-template-columns:1fr 300px;gap:24px;align-items:start}
.map{width:100%;border-radius:var(--r);border:1px solid var(--ln);display:block}.seab{fill:var(--sea)}.grid path{stroke:var(--ink);stroke-opacity:.06}
.land{fill:var(--landc);stroke:var(--ink);stroke-opacity:.35;stroke-width:1.2}.zone{fill:var(--accent);fill-opacity:.12;stroke:var(--accent);stroke-dasharray:4 4}
.route{fill:none;stroke:var(--accent);stroke-width:3;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:7 6;animation:dash 1.2s linear infinite}@keyframes dash{to{stroke-dashoffset:-26}}
.boat circle{fill:var(--accent);stroke:#fff;stroke-width:2.5}
.st{cursor:pointer;outline:none}.st circle{fill:var(--sf);stroke:var(--ink);stroke-width:2;transition:r .2s}.st text{font-size:11px;font-weight:700;fill:var(--ink)}.st.on circle{fill:var(--accent);stroke:var(--accent)}.st:hover circle,.st:focus circle{r:8}.st.dim{opacity:.35}
.nmark{font-size:12px;font-weight:800;fill:var(--ink)}.nm{stroke:var(--ink);fill:none;stroke-width:1.5}
.minfo{background:var(--sf);border:1px solid var(--ln);border-radius:var(--r);padding:22px}.minfo h3{font-family:var(--disp);font-weight:var(--dw);font-size:1.4rem;line-height:1.15;margin:6px 0}
.mi-r{margin:14px 0 0 18px;font-size:.88rem}.mi-r li{padding:2px 0}.zn{margin-top:12px}
.bk{background:var(--alt)}.bi{display:grid;grid-template-columns:1fr 360px;gap:40px;align-items:start}.bl{display:grid;gap:20px}
.opts{display:grid;gap:10px}.opt{display:flex;align-items:center;gap:14px;background:var(--sf);border:1px solid var(--ln);border-radius:calc(var(--r)*.7);padding:14px 16px;cursor:pointer}
.opt input{accent-color:var(--accent);width:18px;height:18px}.opt span{flex:1}.opt small{display:block;color:var(--mu);font-size:.8rem}.opt em{font-style:normal;font-weight:800;text-align:right;white-space:nowrap}.opt em small{font-weight:600}
.opt:has(input:checked){border-color:var(--accent);box-shadow:inset 0 0 0 1px var(--accent)}
.cal{background:var(--sf);border:1px solid var(--ln);border-radius:var(--r);padding:18px}.cal-h{display:flex;justify-content:space-between;align-items:center;margin-bottom:12px}.cal-h b{text-transform:capitalize}
.cal-h button{width:34px;height:34px;border-radius:50%;border:1px solid var(--ln);background:var(--bg);cursor:pointer;font-size:1.1rem}.cal-h button:disabled{opacity:.3}
.cal-g{display:grid;grid-template-columns:repeat(7,1fr);gap:5px}.cal-g .dn{font-size:.66rem;font-weight:700;text-transform:uppercase;color:var(--mu);text-align:center;padding-bottom:4px}
.cd{aspect-ratio:1;border:0;border-radius:8px;font-weight:700;font-size:.86rem;cursor:pointer;background:color-mix(in srgb,#22a55b 16%,var(--sf));position:relative}
.cd.few{background:color-mix(in srgb,#f0a020 22%,var(--sf))}.cd.full{background:color-mix(in srgb,#d9452b 14%,var(--sf));color:var(--mu);text-decoration:line-through;cursor:not-allowed}
.cd.off,.cd.past{background:transparent;color:var(--mu);opacity:.45;cursor:not-allowed}.cd.on{background:var(--accent);color:var(--onac)}.cd.hi:after{content:"";position:absolute;top:4px;right:4px;width:5px;height:5px;border-radius:50%;background:var(--a2)}
.leg{display:flex;flex-wrap:wrap;align-items:center;gap:6px 12px;font-size:.74rem;color:var(--mu);margin-top:12px}.leg span{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:-6px}
.l1{background:color-mix(in srgb,#22a55b 30%,#fff)}.l2{background:color-mix(in srgb,#f0a020 40%,#fff)}.l3{background:color-mix(in srgb,#d9452b 30%,#fff)}.l4{border:1px solid var(--ln)}
.r2{display:grid;grid-template-columns:1fr 1fr;gap:14px}.r2 label>span,.sum label>span,.lbl{display:block;font-size:.66rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--mu);margin-bottom:6px}
select,input{border:1px solid var(--ln);background:var(--sf);border-radius:calc(var(--r)*.5);padding:11px 12px;outline:none;width:100%}
.exs{display:grid;grid-template-columns:1fr 1fr;gap:8px}.ex{display:flex;align-items:center;gap:10px;background:var(--sf);border:1px solid var(--ln);border-radius:calc(var(--r)*.6);padding:11px 12px;cursor:pointer;font-size:.88rem}
.ex input{width:16px;height:16px;accent-color:var(--accent)}.ex span{flex:1}.ex b{font-size:.8rem;color:var(--accent);white-space:nowrap}.ex:has(input:checked){border-color:var(--accent)}
.inc{list-style:none;display:flex;flex-wrap:wrap;gap:6px 16px;font-size:.84rem;color:var(--mu)}.inc li:before{content:"✓ ";color:var(--accent);font-weight:800}.inc .ih{width:100%;font-weight:700;color:var(--ink)}.inc .ih:before{content:""}
.sum{position:sticky;top:90px;background:var(--sf);border:1px solid var(--ln);border-radius:var(--r);padding:24px;display:grid;gap:12px;box-shadow:0 20px 40px -30px rgba(0,0,0,.4)}
.sum h3{font-family:var(--disp);font-weight:var(--dw);font-size:1.5rem}.sl{display:grid;gap:6px;font-size:.88rem}.sl div{display:flex;justify-content:space-between;gap:10px}.sl dt{color:var(--mu)}.sl dd{font-weight:600;text-align:right}
.tot{display:flex;justify-content:space-between;align-items:baseline;border-top:1px solid var(--ln);padding-top:12px}.tot b{font-size:1.6rem;font-family:var(--disp);font-weight:var(--dw)}
.err{outline:2px solid var(--accent)}.ok{text-align:center}.ck{width:46px;height:46px;border-radius:50%;background:var(--accent);color:var(--onac);display:grid;place-items:center;margin:0 auto 10px;font-weight:800}.okt{font-family:var(--disp);font-size:1.15rem;margin-bottom:8px}
.ii{display:flex;justify-content:space-between;align-items:flex-end;gap:20px;flex-wrap:wrap}
.ft{border-top:1px solid var(--ln);padding:34px 0 100px;background:var(--alt)}.ft p{font-size:.8rem;color:var(--mu);margin-top:14px}.ft p a{text-decoration:underline}
.fab{position:fixed;right:16px;bottom:16px;z-index:50;background:#25d366;color:#fff;border-radius:999px;padding:13px 18px;font-weight:700;font-size:.84rem;box-shadow:0 8px 24px rgba(0,0,0,.2);display:flex;align-items:center;gap:8px}.fab .wa{width:18px;height:18px}
.tsw{position:fixed;left:16px;bottom:16px;z-index:60}
.tsw-btn{display:flex;align-items:center;gap:10px;background:#0b0b0b;color:#f3efe8;border:1px solid #333;border-radius:999px;padding:12px 18px;font-weight:700;font-size:.82rem;cursor:pointer;box-shadow:0 10px 30px rgba(0,0,0,.3)}
.tsw-btn .dot{width:14px;height:14px;border-radius:50%;background:conic-gradient(#18a3b5 0 25%,#ff7a45 0 50%,#c9a86a 0 75%,#00a37a 0)}
.tsw-p{position:absolute;left:0;bottom:56px;width:310px;background:#0b0b0b;color:#f3efe8;border-radius:16px;padding:14px;box-shadow:0 20px 50px rgba(0,0,0,.45);display:grid;gap:6px;opacity:0;transform:translateY(8px);pointer-events:none;transition:opacity .2s,transform .2s}
.tsw.open .tsw-p,.tsw:hover .tsw-p{opacity:1;transform:none;pointer-events:auto}
.tsw-h{font-weight:700;font-size:.9rem;padding:4px 6px 8px}.tsw-h small{display:block;font-weight:400;opacity:.65;font-size:.76rem;margin-top:2px}
.tsw-p button{display:flex;align-items:center;gap:12px;background:transparent;border:1px solid transparent;border-radius:10px;padding:9px 10px;cursor:pointer;text-align:left;color:inherit}
.tsw-p button:hover{background:#1f1f22}.tsw-p button[aria-pressed=true]{border-color:#e6cf9d;background:#1f1f22}
.sw{display:flex;flex:none}.sw i{width:18px;height:18px;border-radius:50%;border:2px solid #0b0b0b;margin-left:-6px}.sw i:first-child{margin-left:0}
.tn b{display:block;font-size:.86rem}.tn small{font-size:.74rem;opacity:.65}
@media (max-width:960px){.nav{display:none}.hs,.seai,.mapw,.bi{grid-template-columns:1fr;gap:30px}.sum{position:static}.hs{padding:34px 22px 44px}}
@media (max-width:600px){.sec{padding:56px 0}.wx dl{grid-template-columns:1fr 1fr}.exs,.r2{grid-template-columns:1fr}.opt em{font-size:.88rem}.sticker{width:88px;height:88px;font-size:.66rem}
.st text{font-size:13px}.tsw-btn{padding:11px 14px;font-size:.76rem}.fab span{display:none}.fab{padding:13px}.tsw-p{width:min(310px,calc(100vw - 32px))}}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important;scroll-behavior:auto!important}}
"""

JS = r"""
(function(){
var root=document.documentElement,KEY='pg-ch-tipo',blocks=[].slice.call(document.querySelectorAll('.cx'));
function show(k){if(!blocks.some(function(b){return b.dataset.c===k}))k=blocks[0].dataset.c;blocks.forEach(function(b){b.hidden=b.dataset.c!==k});root.dataset.c=k;try{localStorage.setItem(KEY,k)}catch(_){}
document.querySelectorAll('.tsw-p button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.k===k?'true':'false')});var cx=blocks.filter(function(b){return b.dataset.c===k})[0];if(cx&&cx._sea)cx._sea()}
var sw=document.getElementById('tsw'),btn=sw.querySelector('.tsw-btn');
btn.addEventListener('click',function(){var o=sw.classList.toggle('open');btn.setAttribute('aria-expanded',o)});
sw.querySelectorAll('.tsw-p button').forEach(function(b){b.addEventListener('click',function(){show(b.dataset.k);window.scrollTo({top:0})})});
document.addEventListener('click',function(ev){if(!sw.contains(ev.target)){sw.classList.remove('open');btn.setAttribute('aria-expanded','false')}});
function eur(v){return Math.round(v).toLocaleString('es-ES')+' €'}
function hash(s){var h=0;for(var i=0;i<s.length;i++)h=(h*31+s.charCodeAt(i))|0;return Math.abs(h)}
var MN=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'];
var DIRS=['N','NE','E','SE','S','SO','O','NO'];
blocks.forEach(function(cx){
 var cfg=JSON.parse(cx.dataset.cfg),k=cx.dataset.c,opt=0,date=null;
 // ---- map
 var svg=cx.querySelector('.map'),route=svg.querySelector('.route'),boat=svg.querySelector('.boat'),info=cx.querySelector('.minfo');
 function drawRoute(i){var r=cfg.opts[i].r,pts=r.map(function(s){return cfg.stops[s]}),d='';
  pts.forEach(function(p,j){if(!j){d='M'+p[1]+' '+p[2];return}var q=pts[j-1],mx=(q[1]+p[1])/2+(p[2]-q[2])*.25+18,my=(q[2]+p[2])/2-(p[1]-q[1])*.25-6;d+=' Q'+mx+' '+my+' '+p[1]+' '+p[2]});
  route.setAttribute('d',d);var port=cfg.stops[r[0]];boat.setAttribute('transform','translate('+port[1]+' '+port[2]+')');
  svg.querySelectorAll('.st').forEach(function(g){var on=r.indexOf(g.dataset.s)>-1;g.classList.toggle('on',on);g.classList.toggle('dim',!on)});
  var uniq=[];r.forEach(function(s){if(uniq.indexOf(s)<0)uniq.push(s)});
  info.querySelector('.mi-n').textContent=cfg.opts[i].n;info.querySelector('.mi-d').textContent=cfg.opts[i].d+' · salida desde '+cfg.stops[r[0]][0];
  info.querySelector('.mi-r').innerHTML=uniq.map(function(s){return '<li>'+cfg.stops[s][0]+'</li>'}).join('');
  cx.querySelectorAll('.rt').forEach(function(b){b.classList.toggle('on',+b.dataset.i===i)})}
 cx.querySelectorAll('.rt').forEach(function(b){b.addEventListener('click',function(){drawRoute(+b.dataset.i)})});
 svg.querySelectorAll('.st').forEach(function(g){function f(){var s=cfg.stops[g.dataset.s];info.querySelector('.mi-n').textContent=s[0];info.querySelector('.mi-d').textContent=s[3]}
  g.addEventListener('click',f);g.addEventListener('keydown',function(ev){if(ev.key==='Enter')f()})});
 drawRoute(0);
 // ---- sea conditions
 var thr=cfg.thr,loaded=false;
 function paint(w,g,dir,wave,src){cx.querySelector('.w-wind').textContent=Math.round(w)+' nudos';cx.querySelector('.w-gust').textContent=Math.round(g)+' nudos';
  cx.querySelector('.w-dir').textContent=DIRS[Math.round(dir/45)%8];cx.querySelector('.w-wave').textContent=wave==null?'–':wave.toFixed(1)+' m';
  var lvl=(w<=thr[0]&&(wave==null||wave<=thr[1]))?'g':(w<=thr[2]&&(wave==null||wave<=thr[3]))?'a':'r',L=cx.querySelector('.light');L.className='light '+lvl;
  L.querySelector('.lt-t').textContent={g:'Buen día para salir',a:'Salimos con precaución',r:'Hoy no salimos'}[lvl];
  L.querySelector('.lt-s').textContent={g:'Mar en calma, ideal para nadar y hacer snorkel.',a:'Puede haber algo de movimiento: elegimos las calas más protegidas.',r:'Te cambiamos la fecha gratis o te devolvemos el importe.'}[lvl];
  cx.querySelector('.src').textContent=src}
 function sea(){if(loaded)return;loaded=true;var ctl=('AbortController' in window)?new AbortController():null;var to=setTimeout(function(){if(ctl)ctl.abort()},6000);
  var q='latitude='+cfg.lat+'&longitude='+cfg.lon;
  Promise.all([fetch('https://api.open-meteo.com/v1/forecast?'+q+'&current=wind_speed_10m,wind_gusts_10m,wind_direction_10m&wind_speed_unit=kn',{signal:ctl&&ctl.signal}).then(function(r){return r.json()}),
   fetch('https://marine-api.open-meteo.com/v1/marine?'+q+'&current=wave_height',{signal:ctl&&ctl.signal}).then(function(r){return r.json()}).catch(function(){return null})])
  .then(function(a){clearTimeout(to);var c=a[0].current,wv=a[1]&&a[1].current?a[1].current.wave_height:null;paint(c.wind_speed_10m,c.wind_gusts_10m,c.wind_direction_10m,wv,'Datos en tiempo real de Open-Meteo · '+new Date().toLocaleTimeString('es-ES',{hour:'2-digit',minute:'2-digit'}))})
  .catch(function(){paint(9,13,90,0.4,'Datos de ejemplo (no se pudo conectar con el servicio meteorológico).')})}
 cx._sea=sea;if(!cx.hidden)sea();
 // ---- calendar & price
 var today=new Date();today.setHours(0,0,0,0);var view=new Date(today.getFullYear(),today.getMonth(),1);
 for(var g=0;g<12&&cfg.season.indexOf(view.getMonth()+1)<0;g++)view.setMonth(view.getMonth()+1);
 var minView=new Date(today.getFullYear(),today.getMonth(),1),grid=cx.querySelector('.cal-g');
 function avail(d){if(d<today)return 'past';if(cfg.season.indexOf(d.getMonth()+1)<0)return 'off';var h=hash(k+opt+d.toDateString())%10;return h<2?'full':h<4?'few':'ok'}
 function cal(){cx.querySelector('.cal-m').textContent=MN[view.getMonth()]+' '+view.getFullYear();cx.querySelector('.prev').disabled=view<=minView;
  grid.innerHTML=['L','M','X','J','V','S','D'].map(function(x){return '<span class="dn">'+x+'</span>'}).join('');
  var first=(view.getDay()+6)%7;for(var i=0;i<first;i++)grid.appendChild(document.createElement('span'));
  var days=new Date(view.getFullYear(),view.getMonth()+1,0).getDate();
  for(var dd=1;dd<=days;dd++){var d=new Date(view.getFullYear(),view.getMonth(),dd),a=avail(d),b=document.createElement('button');b.type='button';b.textContent=dd;
   b.className='cd'+(a==='ok'?'':' '+a)+(cfg.high.indexOf(d.getMonth()+1)>-1&&a!=='off'&&a!=='past'?' hi':'')+(date&&d.getTime()===date.getTime()?' on':'');
   b.disabled=a==='full'||a==='off'||a==='past';b.title={ok:'Libre',few:'Últimas plazas',full:'Completo',off:'Fuera de temporada',past:''}[a];
   (function(d){b.addEventListener('click',function(){date=d;cal();price()})})(d);grid.appendChild(b)}}
 cx.querySelector('.prev').addEventListener('click',function(){view.setMonth(view.getMonth()-1);cal()});
 cx.querySelector('.next').addEventListener('click',function(){view.setMonth(view.getMonth()+1);cal()});
 var ppl=cx.querySelector('.ppl'),qty=cx.querySelector('.qty'),qw=cx.querySelector('.qtyw'),go=cx.querySelector('.go');
 function price(){var o=cfg.opts[opt],n=+ppl.value,base=o.p,lines=[];qw.hidden=o.unit!=='moto';
  if(cfg.per==='persona')base=o.unit==='moto'?o.p*(+qty.value):o.p*n;
  var hi=date&&cfg.high.indexOf(date.getMonth()+1)>-1,sup=hi?Math.round(base*.15):0;
  lines.push([o.n+(cfg.per==='persona'&&o.unit!=='moto'?' × '+n:o.unit==='moto'?' × '+qty.value+' moto(s)':''),eur(base)]);if(hi)lines.push(['Temporada alta (+15 %)',eur(sup)]);
  var ex=0;cx.querySelectorAll('.ex input:checked').forEach(function(c){var p=+c.dataset.p,v=c.dataset.u==='pers'?p*n:p;ex+=v;lines.push([c.parentNode.querySelector('span').textContent,eur(v)])});
  var tot=base+sup+ex;cx.querySelector('.sl').innerHTML='<div><dt>Fecha</dt><dd>'+(date?date.toLocaleDateString('es-ES',{weekday:'short',day:'numeric',month:'long'}):'Elige en el calendario')+'</dd></div><div><dt>Personas</dt><dd>'+n+'</dd></div>'+lines.map(function(l){return '<div><dt>'+l[0]+'</dt><dd>'+l[1]+'</dd></div>'}).join('');
  cx.querySelector('.tot b').textContent=eur(tot);cx.querySelector('.dep').textContent='Señal para reservar (30 %): '+eur(tot*.3)+' · Resto el día de la salida';
  go.disabled=!date;go.textContent=date?'Reservar y pagar señal':'Elige una fecha';go._t=tot}
 cx.querySelectorAll('.opt input').forEach(function(r){r.addEventListener('change',function(){opt=+r.value;date=null;cal();price();drawRoute(opt)})});
 [ppl,qty].forEach(function(s){s.addEventListener('change',price)});cx.querySelectorAll('.ex input').forEach(function(c){c.addEventListener('change',price)});
 go.addEventListener('click',function(){var nm=cx.querySelector('.nm-i'),tel=cx.querySelector('.tel-i'),good=true;[nm,tel].forEach(function(i){var bad=!i.value.trim();i.classList.toggle('err',bad);if(bad)good=false});if(!good)return;
  var ok=cx.querySelector('.sum .ok');ok.querySelector('.okt').textContent=cfg.opts[opt].n+' · '+date.toLocaleDateString('es-ES',{weekday:'long',day:'numeric',month:'long'})+' · '+ppl.value+' pers. · '+eur(go._t);
  [].forEach.call(ok.parentNode.children,function(ch){if(ch!==ok&&ch.tagName!=='H3')ch.hidden=true});ok.hidden=false});
 cal();price();
});
var start=null;try{start=new URLSearchParams(location.search).get('tipo')||localStorage.getItem(KEY)}catch(_){}show(start||blocks[0].dataset.c);
})();
"""


def page():
    blocks = "".join(concept(c, i == 0) for i, c in enumerate(C))
    opts = "".join(f'<button type="button" data-k="{c["key"]}" aria-pressed="false"><span class="sw">{"".join(f"<i style=background:{x}></i>" for x in c["sw"])}</span><span class="tn"><b>{e(c["label"])}</b><small>{e(c["hint"])}</small></span></button>' for c in C)
    ld = {"@context": "https://schema.org", "@type": "LocalBusiness", "name": "PureGrid Charter (ejemplo)", "address": {"@type": "PostalAddress", "addressLocality": "Dénia", "addressRegion": "Alicante", "addressCountry": "ES"}}
    return f"""<!doctype html>
<html lang="es" data-c="excursiones">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Ejemplo de web para chárter náutico y alquiler de barcos: disponibilidad, rutas y precios | PureGrid</title>
<meta name="description" content="Ejemplo de web para excursiones en barco, alquiler sin licencia, chárter de yates y actividades acuáticas en la Costa Blanca: calendario de disponibilidad, mapa de rutas, extras y estado del mar en vivo.">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://api.open-meteo.com" crossorigin>
<script>try{{var c=new URLSearchParams(location.search).get('tipo')||localStorage.getItem('pg-ch-tipo');if(c)document.documentElement.dataset.c=c}}catch(_){{}}</script>
<link rel="preload" as="font" type="font/woff2" href="/ejemplos/fonts/manrope-latin-800-normal.woff2" crossorigin>
<link rel="stylesheet" href="{BASE}/ch.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head><body>
<div class="demo">Web de ejemplo creada por <a href="/">PureGrid</a> · Negocios ficticios · <a href="{e(DEMO_WA)}" target="_blank" rel="noopener">Quiero una web así</a></div>
{blocks}
<div class="tsw" id="tsw"><button type="button" class="tsw-btn" aria-expanded="false" aria-controls="tsw-p"><span class="dot"></span>Cambiar negocio</button>
<div class="tsw-p" id="tsw-p" role="dialog" aria-label="Tipos de negocio náutico"><p class="tsw-h">Cuatro negocios náuticos, una base<small>Cambia de tipo y mira cómo cambian las rutas, los precios, la temporada y el estilo.</small></p>{opts}</div></div>
<a class="fab" href="{e(DEMO_WA)}" target="_blank" rel="noopener">{WA_ICON}<span>Quiero una web así</span></a>
<script src="{BASE}/ch.js" defer></script>
</body></html>"""


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "ch.css").write_text(" ".join(CSS.split()), encoding="utf-8")
    (OUT / "ch.js").write_text(JS.strip(), encoding="utf-8")
    (OUT / "index.html").write_text(page(), encoding="utf-8")
    print("charter built")


if __name__ == "__main__":
    main()
