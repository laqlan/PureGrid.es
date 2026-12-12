"""PureGrid Café example: one site, four café types switchable live.

Output: public/ejemplos/cafe/index.html (+ cf.css, cf.js)
Run:    python3 tools/build_cafe.py
Features: live open/closed status, order-ahead pickup, loyalty stamp card, cake orders.
"""
import html, json, pathlib, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "public" / "ejemplos" / "cafe"
BASE = "/ejemplos/cafe"
e = lambda s: html.escape(str(s), quote=True)
DEMO_WA = "https://wa.me/34625086391?text=" + urllib.parse.quote("Hola Lachlan, he visto el ejemplo de cafetería de PureGrid y quiero una web así.")

IMG = {"cafe": ("/ejemplos/img/cafe.webp", "/ejemplos/img/cafe-sm.webp"),
       "street": ("/img/street.webp", "/ejemplos/img/street-sm.webp"),
       "studio": ("/img/studio.webp", "/ejemplos/img/studio-sm.webp"),
       "terrace": ("/img/hero.webp", "/ejemplos/img/villas-sm.webp")}

# hours: index 0 = Sunday ... 6 = Saturday; None = closed; ("08:00","15:00")
C = [
    dict(key="especialidad", sub="Café", label="Café de especialidad", hint="Tueste propio, minimal",
         sw=["#fbf8f3", "#3b2a20", "#c27c4b"], img="cafe", place="Casco antiguo, Jávea",
         ey="Café de especialidad · Tueste propio · Jávea",
         h1="Café bien hecho, sin prisas",
         lead="Tostamos en pequeños lotes cada semana y preparamos cada taza como si fuera la primera. Bollería del día y un rincón tranquilo para empezar.",
         facts=[("Tueste propio", "lotes pequeños cada semana"), ("Leche local", "o de avena sin coste extra"), ("Grano", "en venta para casa")],
         hours=[("08:30", "14:00"), ("08:00", "15:00"), ("08:00", "15:00"), ("08:00", "15:00"), ("08:00", "15:00"), ("08:00", "15:00"), ("08:30", "15:00")],
         menu=[("Café", [("Espresso", 1.6), ("Flat white", 3.2), ("Cortado", 1.9), ("Filtro del día (V60)", 3.5), ("Cold brew", 3.8)]),
               ("Para acompañar", [("Croissant de mantequilla", 2.4), ("Pain au chocolat", 2.6), ("Tostada de masa madre con tomate", 3.9), ("Banana bread", 3.2)])],
         loyalty="Cada café cuenta. El décimo, invitamos nosotros.", stamp="cup",
         cakes=["Tarta de zanahoria", "Tarta de queso", "Bandeja de mini croissants (20 u.)", "Banana bread entero"],
         cake_t="Tartas y bandejas por encargo", cake_d="Para cumpleaños, oficinas o un domingo en casa. Encárgalas con 48 horas de antelación y recógelas a tu hora."),
    dict(key="horno", sub="Horno", label="Panadería artesana", hint="Obrador, masa madre, de siempre",
         sw=["#f7f0e2", "#5a3a1e", "#b8873e"], img="street", place="Calle Mayor, Teulada",
         ey="Horno artesano desde 1962 · Teulada",
         h1="Pan de masa madre recién salido del horno",
         lead="Tercera generación horneando con leña y harina de la comarca. Pan, cocas, ensaimadas y la tortada de almendra de los domingos.",
         facts=[("Desde 1962", "tres generaciones"), ("Masa madre", "fermentación de 24 h"), ("Horno de leña", "cada madrugada")],
         hours=[("07:00", "13:30"), ("07:00", "14:00"), ("07:00", "14:00"), ("07:00", "14:00"), ("07:00", "14:00"), ("07:00", "14:00"), ("07:00", "14:00")],
         menu=[("Panes", [("Hogaza de masa madre (1 kg)", 4.8), ("Barra de leña", 1.3), ("Pan de centeno y nueces", 3.9), ("Pan de molde integral", 3.5)]),
               ("Dulces y cocas", [("Coca de tomate y pimiento", 2.5), ("Ensaimada", 1.8), ("Coca de llanda (porción)", 2.2), ("Pastissets de boniato (4 u.)", 4.0)])],
         loyalty="Tu pan de cada día tiene premio: la décima hogaza es gratis.", stamp="bread",
         cakes=["Tortada de almendra", "Coca de llanda grande", "Roscón de Reyes (temporada)", "Bandeja de pastas variadas"],
         cake_t="Encargos para fiestas y celebraciones", cake_d="Tortadas, roscones y bandejas de pastas como las de toda la vida. Encárgalos con dos días de antelación."),
    dict(key="brunch", sub="Brunch", label="Brunch y portátil", hint="Todo el día, luminoso, nómadas",
         sw=["#f4f1ec", "#2f3a2f", "#d99a86"], img="studio", place="Centro, Moraira",
         ey="Brunch todo el día · Wifi · Moraira",
         h1="Brunch todo el día y una mesa para trabajar",
         lead="Huevos, bowls y tostadas de masa madre hasta las 16:00. Wifi rápido, enchufes en cada mesa y café que no se acaba.",
         facts=[("Brunch", "hasta las 16:00"), ("Wifi 600 Mb", "y enchufes en cada mesa"), ("Vegano", "opciones en toda la carta")],
         hours=[("09:00", "16:00"), None, ("09:00", "16:00"), ("09:00", "16:00"), ("09:00", "16:00"), ("09:00", "16:00"), ("09:00", "16:00")],
         menu=[("Brunch", [("Huevos benedict", 11.5), ("Tostada de aguacate y huevo poché", 9.5), ("Bowl de açaí", 8.9), ("Tortitas con fruta y sirope", 9.0)]),
               ("Bebidas", [("Flat white", 3.2), ("Matcha latte", 3.9), ("Zumo de naranja natural", 3.5), ("Smoothie verde", 4.8)])],
         loyalty="Para los habituales del portátil: el décimo café corre de nuestra cuenta.", stamp="cup",
         cakes=["Tarta de zanahoria", "Bandeja de brunch para 6", "Granola casera (1 kg)", "Bizcocho de limón y amapola"],
         cake_t="Bandejas de brunch y tartas por encargo", cake_d="Bandejas para reuniones, cumpleaños o un brunch en casa con amigos. Encárgalas con 48 horas de antelación."),
    dict(key="playa", sub="Beach Café", label="Café de playa", hint="Pies en la arena, de mañana a puesta de sol",
         sw=["#f6f2e8", "#1d4e6b", "#f2b33d"], img="terrace", place="Playa del Arenal, Calpe",
         ey="Café de playa · Calpe · Del desayuno al atardecer",
         h1="Del primer café al último atardecer",
         lead="Desayunos frente al mar, bocadillos para la playa, smoothies y una terraza para ver cómo el sol se esconde detrás del Peñón.",
         facts=[("Frente al mar", "terraza en la arena"), ("Para llevar", "bocadillos y neveras"), ("Atardecer", "abiertos hasta las 21:00")],
         hours=[("09:00", "21:00"), ("09:00", "21:00"), ("09:00", "21:00"), ("09:00", "21:00"), ("09:00", "21:00"), ("09:00", "21:30"), ("09:00", "21:30")],
         menu=[("Desayunos y bocadillos", [("Tostada con tomate y jamón", 5.5), ("Bocadillo de tortilla", 5.0), ("Bocadillo vegetal", 5.5), ("Croissant a la plancha", 2.5)]),
               ("Bebidas frías", [("Smoothie de mango y maracuyá", 5.0), ("Granizado de limón", 3.5), ("Café con hielo", 2.8), ("Horchata", 3.2)])],
         loyalty="Diez cafés frente al mar y el siguiente lo pagamos nosotros.", stamp="sun",
         cakes=["Nevera de picnic para 2", "Nevera de picnic para 4", "Tarta de cumpleaños de playa", "Bandeja de fruta"],
         cake_t="Picnics de playa y celebraciones", cake_d="Te preparamos una nevera con bocadillos, fruta y bebidas para pasar el día en la playa, o una tarta para celebrar al atardecer."),
]

STAMPS = {
    "cup": '<path d="M5 9h11v5a5 5 0 0 1-10 0z"/><path d="M16 10h2a2 2 0 0 1 0 4h-2"/>',
    "bread": '<path d="M4 13c0-4 4-6 8-6s8 2 8 6v4H4z"/><path d="M9 9l-1 3M13 8.5l-1 3.5M17 9.5 16 12"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6 7 7M17 17l1.4 1.4M5.6 18.4 7 17M17 7l1.4-1.4"/>',
}
LOGOS = {
    "especialidad": '<path d="M14 20h18v6a9 9 0 0 1-18 0z"/><path d="M32 22h2a3 3 0 0 1 0 6h-2"/><path d="M19 11c-1.5 2 1.5 3 0 5M25 11c-1.5 2 1.5 3 0 5"/>',
    "horno": '<path d="M12 30c0-7 5-12 12-12s12 5 12 12z"/><path d="M12 33h24"/><path d="M19 20l-1 5M24 19v6M29 20l1 5"/>',
    "brunch": '<circle cx="24" cy="25" r="10"/><circle cx="24" cy="25" r="4"/><path d="M24 9v4"/>',
    "playa": '<path d="M24 16a8 8 0 0 1 8 8H16a8 8 0 0 1 8-8z"/><path d="M12 32c4-2 8-2 12 0s8 2 12 0"/><path d="M24 10v3M14 14l2 2M34 14l-2 2"/>',
}
DAYS = ["Domingo", "Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado"]
WA_ICON = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" class="wa"><path d="M12.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.88 11.88 0 0 0 5.68 1.45c6.55 0 11.89-5.34 11.89-11.89S18.6 0 12.05 0zm5.42 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.08-.3-.15-1.26-.46-2.39-1.48-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.6.13-.14.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.03-.52-.07-.15-.67-1.61-.91-2.2-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48s1.06 2.88 1.21 3.07c.15.2 2.1 3.2 5.08 4.49 2.48 1.07 2.99.86 3.53.8.57-.06 1.76-.72 2.01-1.41.25-.7.25-1.29.17-1.41-.07-.13-.27-.2-.57-.35z"/></svg>'


def eur(v):
    return f"{v:.2f}".replace(".", ",") + " €"


def logo(k):
    return f'<svg viewBox="0 0 48 48" class="mk" aria-hidden="true"><rect x="2" y="2" width="44" height="44" style="rx:calc(var(--lr) * 1px)" fill="none" stroke="currentColor" stroke-width="1.2"/><g fill="none" stroke="var(--accent)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{LOGOS[k]}</g></svg>'


def concept(c, first):
    k = c["key"]
    h, hs = IMG[c["img"]]
    lz = "" if first else ' loading="lazy"'
    facts = "".join(f"<div><b>{e(a)}</b><span>{e(b)}</span></div>" for a, b in c["facts"])
    menu = ""
    for cat, items in c["menu"]:
        lis = "".join(f'<li class="it" data-n="{e(n)}" data-p="{p}"><span class="nm">{e(n)}</span><span class="pr">{eur(p)}</span><span class="qty"><button type="button" class="dec" aria-label="Quitar uno">−</button><b>0</b><button type="button" class="inc" aria-label="Añadir uno">+</button></span></li>' for n, p in items)
        menu += f'<div class="mcat"><h3>{e(cat)}</h3><ul>{lis}</ul></div>'
    hrs = "".join(f'<li data-d="{i}"><span>{DAYS[i]}</span><b>{"Cerrado" if c["hours"][i] is None else c["hours"][i][0] + " – " + c["hours"][i][1]}</b></li>' for i in [1, 2, 3, 4, 5, 6, 0])
    st = STAMPS[c["stamp"]]
    stamps = "".join(f'<li><svg viewBox="0 0 24 24" aria-hidden="true">{st}</svg></li>' for _ in range(10))
    cakes = "".join(f"<option>{e(x)}</option>" for x in c["cakes"])
    hours_json = e(json.dumps(c["hours"]))
    return f"""<div class="cx" data-c="{k}" data-hours="{hours_json}"{"" if first else " hidden"}>
<header class="hd"><div class="w hdi">
<a href="#" class="logo">{logo(k)}<span class="lt"><b>PureGrid</b><small>{e(c['sub'])}</small></span></a>
<nav class="nav"><a href="#{k}-pedir">Pedir para recoger</a><a href="#{k}-tarjeta">Tarjeta</a><a href="#{k}-encargos">Encargos</a><a href="#{k}-horario">Horario</a></nav>
<p class="live" aria-live="polite"><i></i><span>…</span></p></div></header>
<section class="hero"><div class="w hi">
<div class="ht"><p class="ey">{e(c['ey'])}</p><h1 class="d">{e(c['h1'])}</h1><p class="lead">{e(c['lead'])}</p>
<div class="hb"><a class="btn ac" href="#{k}-pedir">Pedir para recoger</a><a class="btn ol" href="#{k}-horario">Cómo llegar</a></div></div>
<div class="himg"><img src="{h}" srcset="{hs} 640w, {h} 1024w" sizes="(max-width:900px) 100vw, 50vw" alt="" width="1024" height="683"{lz}{' fetchpriority="high"' if first else ''}><p class="badge live"><i></i><span>…</span></p></div>
</div></section>
<div class="facts w">{facts}</div>

<section class="sec" id="{k}-pedir"><div class="w oi">
<div><p class="ey">Pide antes, recoge sin esperar</p><h2 class="d">Pedir para recoger</h2>
<p class="sub">Elige, dinos a qué hora pasas y te lo tenemos listo. Pagas al recoger.</p>
<div class="menu">{menu}</div></div>
<aside class="cart"><h3>Tu pedido</h3><ul class="lines"><li class="empty">Añade algo de la carta.</li></ul>
<p class="tot"><span>Total</span><b>0,00 €</b></p>
<label><span>Hora de recogida</span><select class="pick"></select></label>
<label><span>Nombre</span><input class="who" autocomplete="given-name" placeholder="Para llamarte"></label>
<button type="button" class="btn ac send" disabled>Enviar pedido</button>
<div class="ok" hidden><p class="ck">✓</p><p class="okt"></p><p class="muted"><b>Esto es una web de ejemplo:</b> en tu web real el pedido te llegaría por WhatsApp o a la tablet del local.</p><button type="button" class="lnk again">Hacer otro pedido</button></div>
</aside></div></section>

<section class="sec loy" id="{k}-tarjeta"><div class="w li">
<div><p class="ey">Tarjeta de fidelidad</p><h2 class="d">Sin cartón, en tu móvil</h2><p>{e(c['loyalty'])}</p>
<p class="muted lm">Tus sellos se guardan en este móvil. En una web real se suman automáticamente con cada pedido.</p></div>
<div class="card"><div class="ch"><span class="lt"><b>PureGrid</b><small>{e(c['sub'])}</small></span><span class="cnt">0 / 10</span></div>
<ol class="stamps">{stamps}</ol><p class="free" hidden>¡Tu próximo café es gratis! Enséñale esta pantalla al equipo.</p>
<div class="cb"><button type="button" class="btn ac add">Añadir sello (demo)</button><button type="button" class="lnk reset">Reiniciar</button></div></div>
</div></section>

<section class="sec" id="{k}-encargos"><div class="w ei">
<div><p class="ey">Encargos</p><h2 class="d">{e(c['cake_t'])}</h2><p class="sub">{e(c['cake_d'])}</p></div>
<form class="cake" novalidate><label><span>Qué te preparamos</span><select name="p">{cakes}</select></label>
<div class="r2"><label><span>Para cuántas personas</span><select name="s"><option>4–6</option><option selected>8–10</option><option>12–15</option><option>20+</option></select></label>
<label><span>Día de recogida</span><input type="date" name="d" required></label></div>
<label><span>Texto o detalle (opcional)</span><input name="m" placeholder="Ej.: Feliz cumple, Lucía"></label>
<div class="r2"><label><span>Nombre</span><input name="nm" required autocomplete="name"></label><label><span>Teléfono</span><input name="tel" required type="tel" autocomplete="tel"></label></div>
<button class="btn ac" type="submit">Hacer encargo</button>
<div class="ok" hidden><p class="ck">✓</p><p class="okt"></p><p class="muted"><b>Esto es una web de ejemplo:</b> en tu web real el encargo te llegaría por email y WhatsApp.</p></div></form>
</div></section>

<section class="sec hrs" id="{k}-horario"><div class="w hgi">
<div><p class="ey">Horario y ubicación</p><h2 class="d">{e(c['place'])}</h2><p class="live big"><i></i><span>…</span></p></div>
<ul class="hours">{hrs}</ul></div></section>
<footer class="ft"><div class="w"><a href="#" class="logo">{logo(k)}<span class="lt"><b>PureGrid</b><small>{e(c['sub'])}</small></span></a>
<p>© PureGrid {e(c['sub'])} — negocio ficticio. Web de ejemplo diseñada por <a href="/">PureGrid</a> · <a href="/#ejemplos">Ver más ejemplos</a></p></div></footer>
</div>"""


CSS = r"""
@font-face{font-family:Manrope;src:url(/ejemplos/fonts/manrope-latin-400-normal.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:Manrope;src:url(/ejemplos/fonts/manrope-latin-600-normal.woff2) format("woff2");font-weight:600 700;font-display:swap}
@font-face{font-family:Manrope;src:url(/ejemplos/fonts/manrope-latin-800-normal.woff2) format("woff2");font-weight:800;font-display:swap}
@font-face{font-family:Fraunces;src:url(/ejemplos/fonts/fraunces-latin-500-normal.woff2) format("woff2");font-weight:500;font-display:swap}
@font-face{font-family:"Playfair Display";src:url(/ejemplos/fonts/playfair-display-latin-500-normal.woff2) format("woff2");font-weight:500;font-display:swap}
@font-face{font-family:"DM Serif Display";src:url(/ejemplos/fonts/dm-serif-display-latin-400-normal.woff2) format("woff2");font-display:swap}
:root,[data-c=especialidad]{--bg:#fbf8f3;--sf:#fff;--alt:#f2e9dc;--ink:#3b2a20;--mu:#7a675a;--ln:#e8ddcc;--accent:#c27c4b;--a2:#7f8f6a;--onac:#fff;--disp:Fraunces,Georgia,serif;--dw:500;--r:18px;--rb:999px;--lr:12}
[data-c=horno]{--bg:#f7f0e2;--sf:#fcf8ef;--alt:#ede1c8;--ink:#4a3019;--mu:#7d6650;--ln:#dfcfae;--accent:#8a5a2b;--a2:#b8873e;--onac:#fcf8ef;--disp:"Playfair Display",Georgia,serif;--dw:500;--r:4px;--rb:4px;--lr:2}
[data-c=brunch]{--bg:#f4f1ec;--sf:#fff;--alt:#e9e6df;--ink:#2f3a2f;--mu:#6b736a;--ln:#e0ddd5;--accent:#d27f68;--a2:#7a8f6f;--onac:#fff;--disp:Manrope,system-ui,sans-serif;--dw:800;--r:24px;--rb:999px;--lr:14}
[data-c=playa]{--bg:#f6f2e8;--sf:#fffdf7;--alt:#e7eef0;--ink:#1d4e6b;--mu:#5b7382;--ln:#dde4e4;--accent:#f2b33d;--a2:#2a8fb0;--onac:#1d3445;--disp:"DM Serif Display",Georgia,serif;--dw:400;--r:14px;--rb:999px;--lr:24}
*{box-sizing:border-box;margin:0;padding:0}html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{font-family:Manrope,system-ui,sans-serif;background:var(--bg);color:var(--ink);line-height:1.6;-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%;height:auto}a{color:inherit;text-decoration:none}button,input,select{font:inherit;color:inherit}[hidden]{display:none!important}
.w{max-width:1160px;margin:0 auto;padding:0 22px}
.d{font-family:var(--disp);font-weight:var(--dw);line-height:1.05;letter-spacing:-.015em}[data-c=brunch] .d{letter-spacing:-.04em}
.ey{font-size:.7rem;font-weight:700;letter-spacing:.22em;text-transform:uppercase;color:var(--a2)}
.muted{color:var(--mu);font-size:.86rem}.sub{color:var(--mu);margin:12px 0 0;max-width:520px}
.demo{background:#111;color:#eee7dc;font-size:.76rem;text-align:center;padding:7px 14px}.demo a{color:#e6cf9d;font-weight:700;text-decoration:underline}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;background:var(--ink);color:var(--bg);padding:14px 24px;font-size:.84rem;font-weight:700;border-radius:var(--rb);border:1px solid transparent;cursor:pointer;transition:transform .2s,opacity .2s}
.btn:hover{transform:translateY(-1px)}.btn.ac{background:var(--accent);color:var(--onac)}.btn.ol{background:transparent;border-color:var(--ink);color:var(--ink)}.btn:disabled{opacity:.4;cursor:not-allowed;transform:none}
.lnk{background:none;border:0;text-decoration:underline;color:var(--mu);cursor:pointer;font-size:.84rem}
.hd{position:sticky;top:0;z-index:40;background:color-mix(in srgb,var(--bg) 92%,transparent);backdrop-filter:blur(12px);border-bottom:1px solid var(--ln)}
.hdi{display:flex;align-items:center;justify-content:space-between;gap:20px;height:70px}
.logo{display:flex;align-items:center;gap:10px}.mk{width:40px;height:40px;flex:none}
.lt{display:flex;flex-direction:column;line-height:1}.lt b{font-family:var(--disp);font-weight:var(--dw);font-size:1.12rem;letter-spacing:.12em;text-transform:uppercase}.lt small{font-size:.6rem;font-weight:700;letter-spacing:.3em;text-transform:uppercase;color:var(--accent);margin-top:4px}
.nav{display:flex;gap:24px;font-size:.86rem;font-weight:600}.nav a{color:var(--mu)}.nav a:hover{color:var(--ink)}
.live{display:inline-flex;align-items:center;gap:8px;font-size:.8rem;font-weight:700}.live i{width:9px;height:9px;border-radius:50%;background:#b6b0a6;flex:none}.live.open i{background:#2fa35a;box-shadow:0 0 0 4px rgba(47,163,90,.18);animation:pulse 2s infinite}
@keyframes pulse{50%{box-shadow:0 0 0 7px rgba(47,163,90,.06)}}
.live.big{font-size:1rem;margin-top:16px}
.hero{padding:56px 0 40px}.hi{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center}
.ht h1{font-size:clamp(2.4rem,5.6vw,4.4rem);margin:14px 0 16px}.lead{color:var(--mu);font-size:1.06rem;max-width:520px}.hb{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}
.himg{position:relative;border-radius:var(--r);overflow:hidden;aspect-ratio:4/5}.himg img{width:100%;height:100%;object-fit:cover}
[data-c=especialidad] .himg img{object-position:60% center}[data-c=horno] .himg{border-radius:200px 200px var(--r) var(--r)}[data-c=playa] .himg img{object-position:30% center}
.badge{position:absolute;left:16px;bottom:16px;background:var(--sf);color:var(--ink);padding:9px 14px;border-radius:999px;box-shadow:0 8px 20px rgba(0,0,0,.15)}
.facts{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-bottom:20px}.facts div{background:var(--alt);border-radius:var(--r);padding:20px}.facts b{display:block;font-family:var(--disp);font-weight:var(--dw);font-size:1.2rem}.facts span{font-size:.84rem;color:var(--mu)}
.sec{padding:76px 0}h2.d{font-size:clamp(1.9rem,4.2vw,2.9rem);margin-top:10px}
.oi{display:grid;grid-template-columns:1fr 360px;gap:48px;align-items:start}
.menu{margin-top:28px;display:grid;gap:30px}.mcat h3{font-size:.72rem;letter-spacing:.18em;text-transform:uppercase;color:var(--mu);margin-bottom:6px}
.mcat ul{list-style:none}.it{display:grid;grid-template-columns:1fr auto auto;gap:16px;align-items:center;padding:12px 0;border-bottom:1px solid var(--ln)}
.nm{font-family:var(--disp);font-weight:var(--dw);font-size:1.15rem}[data-c=brunch] .nm{font-size:1rem}.pr{color:var(--mu);font-size:.9rem}
.qty{display:flex;align-items:center;gap:8px}.qty b{min-width:16px;text-align:center;font-size:.9rem}
.qty button{width:32px;height:32px;border-radius:50%;border:1px solid var(--ln);background:var(--sf);cursor:pointer;font-weight:700;line-height:1}.qty .inc{background:var(--accent);color:var(--onac);border-color:var(--accent)}
.it.has .nm{color:var(--accent)}
.cart{position:sticky;top:90px;background:var(--sf);border:1px solid var(--ln);border-radius:var(--r);padding:24px;display:grid;gap:14px;box-shadow:0 20px 40px -30px rgba(0,0,0,.35)}
.cart h3{font-family:var(--disp);font-weight:var(--dw);font-size:1.4rem}.lines{list-style:none;font-size:.9rem}.lines li{display:flex;justify-content:space-between;gap:10px;padding:5px 0}.lines .empty{color:var(--mu)}
.tot{display:flex;justify-content:space-between;border-top:1px solid var(--ln);padding-top:12px;font-weight:800}
.cart label,.cake label{display:flex;flex-direction:column;gap:6px}.cart label span,.cake label span{font-size:.66rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--mu)}
.cart input,.cart select,.cake input,.cake select{border:1px solid var(--ln);background:var(--bg);border-radius:calc(var(--r)*.6);padding:11px 12px;outline:none;width:100%}
.ok{text-align:center}.ck{width:46px;height:46px;border-radius:50%;background:var(--a2);color:#fff;display:grid;place-items:center;margin:0 auto 10px;font-weight:800}.okt{font-family:var(--disp);font-size:1.2rem;margin-bottom:8px}
.err{outline:2px solid var(--accent)}
.loy{background:var(--alt)}.li{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center}.li>div>p{color:var(--mu);margin-top:14px}.lm{margin-top:14px}
.card{background:var(--ink);color:var(--bg);border-radius:calc(var(--r) + 6px);padding:26px;box-shadow:0 30px 60px -30px rgba(0,0,0,.5)}
[data-c=playa] .card{background:linear-gradient(135deg,#1d4e6b,#2a8fb0)}
.card .lt small{color:var(--accent)}.ch{display:flex;justify-content:space-between;align-items:center}.cnt{font-weight:800;font-size:1.1rem}
.stamps{list-style:none;display:grid;grid-template-columns:repeat(5,1fr);gap:10px;margin:22px 0}
.stamps li{aspect-ratio:1;border-radius:50%;border:1.5px dashed color-mix(in srgb,var(--bg) 45%,transparent);display:grid;place-items:center;transition:background .3s,transform .3s}
.stamps svg{width:58%;height:58%;fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round;opacity:.25}
.stamps li.on{background:var(--accent);border:0;color:var(--onac);transform:rotate(-8deg)}.stamps li.on svg{opacity:1}
.free{background:var(--accent);color:var(--onac);padding:12px;border-radius:10px;font-weight:700;text-align:center;margin-bottom:14px}
.cb{display:flex;align-items:center;gap:16px}.card .btn.ac{background:var(--bg);color:var(--ink)}.card .lnk{color:inherit;opacity:.7}
.ei{display:grid;grid-template-columns:.9fr 1.1fr;gap:56px;align-items:start}
.cake{background:var(--sf);border:1px solid var(--ln);border-radius:var(--r);padding:28px;display:grid;gap:16px}.r2{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.hrs{border-top:1px solid var(--ln)}.hgi{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:start}
.hours{list-style:none}.hours li{display:flex;justify-content:space-between;padding:11px 0;border-bottom:1px solid var(--ln)}.hours span{color:var(--mu)}.hours li.today{font-weight:800}.hours li.today span{color:var(--ink)}
.ft{border-top:1px solid var(--ln);padding:34px 0 100px;background:var(--alt)}.ft p{font-size:.8rem;color:var(--mu);margin-top:14px}.ft p a{text-decoration:underline}
.fab{position:fixed;right:16px;bottom:16px;z-index:50;background:#25d366;color:#fff;border-radius:999px;padding:13px 18px;font-weight:700;font-size:.84rem;box-shadow:0 8px 24px rgba(0,0,0,.2);display:flex;align-items:center;gap:8px}.fab .wa{width:18px;height:18px}
.tsw{position:fixed;left:16px;bottom:16px;z-index:60}
.tsw-btn{display:flex;align-items:center;gap:10px;background:#111;color:#f3efe8;border:1px solid #333;border-radius:999px;padding:12px 18px;font-weight:700;font-size:.82rem;cursor:pointer;box-shadow:0 10px 30px rgba(0,0,0,.3)}
.tsw-btn .dot{width:14px;height:14px;border-radius:50%;background:conic-gradient(#c27c4b 0 25%,#b8873e 0 50%,#d27f68 0 75%,#2a8fb0 0)}
.tsw-p{position:absolute;left:0;bottom:56px;width:310px;background:#111;color:#f3efe8;border-radius:16px;padding:14px;box-shadow:0 20px 50px rgba(0,0,0,.45);display:grid;gap:6px;opacity:0;transform:translateY(8px);pointer-events:none;transition:opacity .2s,transform .2s}
.tsw.open .tsw-p,.tsw:hover .tsw-p{opacity:1;transform:none;pointer-events:auto}
.tsw-h{font-weight:700;font-size:.9rem;padding:4px 6px 8px}.tsw-h small{display:block;font-weight:400;opacity:.65;font-size:.76rem;margin-top:2px}
.tsw-p button{display:flex;align-items:center;gap:12px;background:transparent;border:1px solid transparent;border-radius:10px;padding:9px 10px;cursor:pointer;text-align:left;color:inherit}
.tsw-p button:hover{background:#1f1f22}.tsw-p button[aria-pressed=true]{border-color:#e6cf9d;background:#1f1f22}
.sw{display:flex;flex:none}.sw i{width:18px;height:18px;border-radius:50%;border:2px solid #111;margin-left:-6px}.sw i:first-child{margin-left:0}
.tn b{display:block;font-size:.86rem}.tn small{font-size:.74rem;opacity:.65}
@media (max-width:900px){.nav{display:none}.hi,.oi,.li,.ei,.hgi{grid-template-columns:1fr;gap:32px}.himg{aspect-ratio:4/3}[data-c=horno] .himg{border-radius:140px 140px var(--r) var(--r)}.cart{position:static}.hero{padding:34px 0 30px}}
@media (max-width:600px){.sec{padding:56px 0}.facts{grid-template-columns:1fr}.r2{grid-template-columns:1fr}.hdi .live span{font-size:.72rem}.stamps{gap:8px}
.tsw-btn{padding:11px 14px;font-size:.76rem}.fab span{display:none}.fab{padding:13px}.tsw-p{width:min(310px,calc(100vw - 32px))}}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important;scroll-behavior:auto!important}}
"""

JS = r"""
(function(){
var root=document.documentElement,KEY='pg-cf-tipo',blocks=[].slice.call(document.querySelectorAll('.cx'));
function show(k){if(!blocks.some(function(b){return b.dataset.c===k}))k=blocks[0].dataset.c;blocks.forEach(function(b){b.hidden=b.dataset.c!==k});root.dataset.c=k;try{localStorage.setItem(KEY,k)}catch(_){}
document.querySelectorAll('.tsw-p button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.k===k?'true':'false')})}
var start=null;try{start=new URLSearchParams(location.search).get('tipo')||localStorage.getItem(KEY)}catch(_){}show(start||blocks[0].dataset.c);
var sw=document.getElementById('tsw'),btn=sw.querySelector('.tsw-btn');
btn.addEventListener('click',function(){var o=sw.classList.toggle('open');btn.setAttribute('aria-expanded',o)});
sw.querySelectorAll('.tsw-p button').forEach(function(b){b.addEventListener('click',function(){show(b.dataset.k);window.scrollTo({top:0})})});
document.addEventListener('click',function(ev){if(!sw.contains(ev.target)){sw.classList.remove('open');btn.setAttribute('aria-expanded','false')}});
// time in Spain
function now(){var s=new Date().toLocaleString('en-US',{timeZone:'Europe/Madrid'});return new Date(s)}
function mins(t){var p=t.split(':');return +p[0]*60+ +p[1]}
var DN=['domingo','lunes','martes','miércoles','jueves','viernes','sábado'];
function fmt(v){return (v<0?'-':'')+String(Math.floor(v/60)).padStart(2,'0')+':'+String(v%60).padStart(2,'0')}
blocks.forEach(function(cx){
 var H=JSON.parse(cx.dataset.hours);
 function status(){var n=now(),d=n.getDay(),m=n.getHours()*60+n.getMinutes(),h=H[d],txt,open=false;
  if(h&&m>=mins(h[0])&&m<mins(h[1])){open=true;var left=mins(h[1])-m;txt='Abierto ahora · cierra a las '+h[1]+(left<=60?' (en '+left+' min)':'')}
  else{for(var i=0;i<8;i++){var dd=(d+i)%7,hh=H[dd];if(!hh)continue;if(i===0&&m>=mins(hh[0]))continue;txt='Cerrado · abre '+(i===0?'hoy':i===1?'mañana':'el '+DN[dd])+' a las '+hh[0];break}}
  cx.querySelectorAll('.live').forEach(function(el){el.classList.toggle('open',open);el.querySelector('span').textContent=txt});
  cx.querySelectorAll('.hours li').forEach(function(li){li.classList.toggle('today',+li.dataset.d===d)});return {open:open,n:n,d:d,m:m}}
 status();setInterval(status,60000);
 // pickup slots
 var pick=cx.querySelector('.pick');
 function slots(){var s=status(),out=[],h=H[s.d];pick.innerHTML='';
  if(h){var t=Math.max(s.m+15,mins(h[0])+15);t=Math.ceil(t/15)*15;for(;t<=mins(h[1])-15&&out.length<16;t+=15)out.push('Hoy · '+fmt(t))}
  if(!out.length){for(var i=1;i<8;i++){var dd=(s.d+i)%7,hh=H[dd];if(!hh)continue;for(var t2=mins(hh[0])+30;t2<=mins(hh[0])+180;t2+=30)out.push((i===1?'Mañana':DN[dd][0].toUpperCase()+DN[dd].slice(1))+' · '+fmt(t2));break}}
  out.forEach(function(o){var op=document.createElement('option');op.textContent=o;pick.appendChild(op)})}
 slots();
 // cart
 var cart={},lines=cx.querySelector('.lines'),tot=cx.querySelector('.tot b'),send=cx.querySelector('.send');
 function eur(v){return v.toFixed(2).replace('.',',')+' €'}
 function render(){var t=0,html='';Object.keys(cart).forEach(function(n){var c=cart[n];if(!c.q)return;t+=c.q*c.p;html+='<li><span>'+c.q+'× '+n+'</span><span>'+eur(c.q*c.p)+'</span></li>'});
  lines.innerHTML=html||'<li class="empty">Añade algo de la carta.</li>';tot.textContent=eur(t);send.disabled=!t;
  cx.querySelectorAll('.it').forEach(function(it){var c=cart[it.dataset.n],q=c?c.q:0;it.querySelector('.qty b').textContent=q;it.classList.toggle('has',q>0)})}
 cx.querySelectorAll('.it').forEach(function(it){var n=it.dataset.n,p=+it.dataset.p;
  it.querySelector('.inc').addEventListener('click',function(){cart[n]=cart[n]||{q:0,p:p};cart[n].q++;render()});
  it.querySelector('.dec').addEventListener('click',function(){if(cart[n]&&cart[n].q)cart[n].q--;render()})});
 var ok=cx.querySelector('.cart .ok'),who=cx.querySelector('.who');
 send.addEventListener('click',function(){if(!who.value.trim()){who.classList.add('err');who.focus();return}who.classList.remove('err');
  var num=Math.floor(100+Math.random()*900);ok.querySelector('.okt').textContent='Pedido #'+num+' para '+who.value.trim()+' · '+pick.value+' · '+tot.textContent;
  [].forEach.call(ok.parentNode.children,function(ch){if(ch!==ok&&ch.tagName!=='H3')ch.hidden=true});ok.hidden=false});
 cx.querySelector('.again').addEventListener('click',function(){cart={};render();slots();[].forEach.call(ok.parentNode.children,function(ch){ch.hidden=ch===ok})});
 // loyalty
 var LK='pg-cf-sellos-'+cx.dataset.c,count=0;try{count=+localStorage.getItem(LK)||0}catch(_){}
 function stamps(){cx.querySelectorAll('.stamps li').forEach(function(li,i){li.classList.toggle('on',i<count)});cx.querySelector('.cnt').textContent=count+' / 10';cx.querySelector('.free').hidden=count<10;cx.querySelector('.add').disabled=count>=10;try{localStorage.setItem(LK,count)}catch(_){}}
 stamps();cx.querySelector('.add').addEventListener('click',function(){if(count<10)count++;stamps()});cx.querySelector('.reset').addEventListener('click',function(){count=0;stamps()});
 // cakes
 var f=cx.querySelector('.cake'),d=f.querySelector('[name=d]'),min=now();min.setDate(min.getDate()+2);var iso=min.getFullYear()+'-'+String(min.getMonth()+1).padStart(2,'0')+'-'+String(min.getDate()).padStart(2,'0');d.min=iso;d.value=iso;
 f.addEventListener('submit',function(ev){ev.preventDefault();var good=true;['nm','tel','d'].forEach(function(n){var i=f.querySelector('[name='+n+']');var bad=!i.value.trim()||(n==='d'&&i.value<iso);i.classList.toggle('err',bad);if(bad)good=false});if(!good)return;
  var dt=new Date(d.value+'T12:00').toLocaleDateString('es-ES',{weekday:'long',day:'numeric',month:'long'});
  var ok2=f.querySelector('.ok');ok2.querySelector('.okt').textContent=f.querySelector('[name=p]').value+' · '+f.querySelector('[name=s]').value+' personas · recogida el '+dt;
  [].forEach.call(f.children,function(ch){ch.hidden=ch!==ok2});ok2.hidden=false});
});
})();
"""


def page():
    blocks = "".join(concept(c, i == 0) for i, c in enumerate(C))
    opts = "".join(f'<button type="button" data-k="{c["key"]}" aria-pressed="false"><span class="sw">{"".join(f"<i style=background:{x}></i>" for x in c["sw"])}</span><span class="tn"><b>{e(c["label"])}</b><small>{e(c["hint"])}</small></span></button>' for c in C)
    ld = {"@context": "https://schema.org", "@type": "CafeOrCoffeeShop", "name": "PureGrid Café (ejemplo)", "address": {"@type": "PostalAddress", "addressLocality": "Jávea", "addressRegion": "Alicante", "addressCountry": "ES"}}
    return f"""<!doctype html>
<html lang="es" data-c="especialidad">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Ejemplo de web para cafetería: pedidos para recoger, tarjeta de fidelidad y encargos | PureGrid</title>
<meta name="description" content="Ejemplo de web para cafeterías, panaderías y brunch en la Costa Blanca: estado abierto/cerrado en vivo, pedidos para recoger, tarjeta de fidelidad en el móvil y encargos de tartas.">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<script>try{{var c=new URLSearchParams(location.search).get('tipo')||localStorage.getItem('pg-cf-tipo');if(c)document.documentElement.dataset.c=c}}catch(_){{}}</script>
<link rel="preload" as="font" type="font/woff2" href="/ejemplos/fonts/manrope-latin-400-normal.woff2" crossorigin>
<link rel="stylesheet" href="{BASE}/cf.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head><body>
<div class="demo">Web de ejemplo creada por <a href="/">PureGrid</a> · Negocios ficticios · <a href="{e(DEMO_WA)}" target="_blank" rel="noopener">Quiero una web así</a></div>
{blocks}
<div class="tsw" id="tsw"><button type="button" class="tsw-btn" aria-expanded="false" aria-controls="tsw-p"><span class="dot"></span>Cambiar cafetería</button>
<div class="tsw-p" id="tsw-p" role="dialog" aria-label="Tipos de cafetería"><p class="tsw-h">Cuatro cafeterías, una base<small>Cambia de tipo y mira cómo cambian el estilo, la carta, el horario y los encargos.</small></p>{opts}</div></div>
<a class="fab" href="{e(DEMO_WA)}" target="_blank" rel="noopener">{WA_ICON}<span>Quiero una web así</span></a>
<script src="{BASE}/cf.js" defer></script>
</body></html>"""


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "cf.css").write_text(" ".join(CSS.split()), encoding="utf-8")
    (OUT / "cf.js").write_text(JS.strip(), encoding="utf-8")
    (OUT / "index.html").write_text(page(), encoding="utf-8")
    print("cafe built")


if __name__ == "__main__":
    main()
