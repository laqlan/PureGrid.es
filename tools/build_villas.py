"""PureGrid Villas example: owner villa / rental agency / luxury collection / owner management.

Output: public/ejemplos/villas/index.html (+ vi.css, vi.js)
Run:    python3 tools/build_villas.py
Features: date-range availability calendar with nightly prices, direct-vs-platform comparison,
guest guide, owner income calculator.
"""
import html, json, pathlib, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "public" / "ejemplos" / "villas"
BASE = "/ejemplos/villas"
e = lambda s: html.escape(str(s), quote=True)
DEMO_WA = "https://wa.me/34625086391?text=" + urllib.parse.quote("Hola Lachlan, he visto el ejemplo de alquiler vacacional de PureGrid y quiero una web así.")
IMG = {"terrace": ("/img/hero.webp", "/ejemplos/img/villas-sm.webp"), "pool": ("/ejemplos/img/re_pool.webp", "/ejemplos/img/re_pool-sm.webp"),
       "living": ("/ejemplos/img/realestate.webp", "/ejemplos/img/realestate-sm.webp"), "bedroom": ("/ejemplos/img/re_bedroom.webp", "/ejemplos/img/re_bedroom-sm.webp"),
       "town": ("/ejemplos/img/re_townhouse.webp", "/ejemplos/img/re_townhouse-sm.webp"), "newbuild": ("/ejemplos/img/re_newbuild.webp", "/ejemplos/img/re_newbuild-sm.webp")}

VILLAS = [
    dict(id="olivo", n="Villa Olivo", town="Moraira", g=8, b=4, ba=3, pool=True, low=180, mid=260, high=420, clean=150, dep=500, img="terrace", t="Vistas al mar y piscina climatizada"),
    dict(id="brisa", n="Casa Brisa", town="Jávea", g=6, b=3, ba=2, pool=True, low=130, mid=190, high=310, clean=120, dep=400, img="pool", t="A 5 min a pie de la playa del Arenal"),
    dict(id="penon", n="Villa Peñón", town="Calpe", g=10, b=5, ba=4, pool=True, low=260, mid=380, high=620, clean=200, dep=800, img="newbuild", t="Moderna, con vistas al Peñón de Ifach"),
    dict(id="cala", n="Apartamento Cala", town="Moraira", g=4, b=2, ba=2, pool=True, low=80, mid=120, high=190, clean=80, dep=250, img="bedroom", t="Piscina comunitaria, junto al paseo"),
    dict(id="casco", n="Casa del Casco", town="Benissa", g=5, b=3, ba=2, pool=False, low=75, mid=105, high=160, clean=90, dep=250, img="town", t="Casa de pueblo con terraza y vistas"),
    dict(id="montgo", n="Villa Montgó", town="Jávea", g=10, b=5, ba=5, pool=True, low=290, mid=420, high=690, clean=220, dep=1000, img="living", t="Total privacidad, gimnasio y piscina de 12 m"),
]
BYID = {v["id"]: v for v in VILLAS}

C = [
    dict(key="propietario", sub="Villa Olivo", label="Propietario con una villa", hint="Reserva directa, sin comisiones",
         sw=["#f7f3ec", "#4a5a3c", "#c79a5b"], villas=["olivo"], ey="Villa Olivo · Moraira · Costa Blanca",
         h1="Nuestra casa junto al mar, ahora también la vuestra",
         lead="Una villa familiar con piscina climatizada y vistas al Mediterráneo, a 600 metros de la playa de El Portet. Reservando directamente con nosotros, sin comisiones de plataformas.",
         compare=True, guide=True, calc=False),
    dict(key="agencia", sub="Holidays", label="Agencia de alquiler vacacional", hint="Muchas villas con buscador",
         sw=["#f5f8fb", "#123a5a", "#2f8fd8"], villas=[v["id"] for v in VILLAS], ey="Alquiler vacacional · Moraira · Jávea · Calpe · Benissa",
         h1="Encuentra tu casa de vacaciones en la Costa Blanca",
         lead="Villas y apartamentos revisados uno a uno, atención en tu idioma y un equipo local disponible durante toda tu estancia.",
         compare=True, guide=True, calc=False),
    dict(key="lujo", sub="Collection", label="Colección de villas de lujo", hint="Conserjería, chef, traslados",
         sw=["#0d0f10", "#c6a36a", "#ece6da"], villas=["montgo", "penon", "olivo"], ey="Villas de lujo con servicio · Costa Blanca",
         h1="Villas excepcionales, servicio de hotel cinco estrellas",
         lead="Una colección privada de villas con conserje personal, chef, traslados y experiencias a medida, de la llegada a la despedida.",
         compare=False, guide=True, calc=False),
    dict(key="gestion", sub="Gestión", label="Gestión para propietarios", hint="Calculadora de ingresos",
         sw=["#f4f6f2", "#2c4a3e", "#e07a3f"], villas=["olivo"], ey="Gestión de alquiler vacacional para propietarios · Marina Alta",
         h1="Tu villa alquilada, cuidada y rentable sin que tengas que estar",
         lead="Nos ocupamos de todo: anuncios, precios, huéspedes, limpieza, mantenimiento y licencias. Tú recibes un informe mensual y tus ingresos.",
         compare=True, guide=False, calc=True),
]

LOGOS = {
    "propietario": '<path d="M24 36c0-10 1-16 8-24-1 10-4 17-8 24zM24 36c0-7-2-12-8-17 1 8 4 13 8 17z"/>',
    "agencia": '<path d="M10 24 24 12l14 12"/><path d="M14 22v14h20V22"/><path d="M8 40c4-2 8-2 12 0s8 2 12 0 6-2 8 0"/>',
    "lujo": '<path d="M12 18l6 6 6-12 6 12 6-6-3 16H15z"/>',
    "gestion": '<path d="M12 36V24M20 36V18M28 36V22M36 36V12"/><path d="M10 38h28"/>',
}
WA_ICON = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" class="wa"><path d="M12.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.88 11.88 0 0 0 5.68 1.45c6.55 0 11.89-5.34 11.89-11.89S18.6 0 12.05 0zm5.42 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.08-.3-.15-1.26-.46-2.39-1.48-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.6.13-.14.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.03-.52-.07-.15-.67-1.61-.91-2.2-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48s1.06 2.88 1.21 3.07c.15.2 2.1 3.2 5.08 4.49 2.48 1.07 2.99.86 3.53.8.57-.06 1.76-.72 2.01-1.41.25-.7.25-1.29.17-1.41-.07-.13-.27-.2-.57-.35z"/></svg>'


def logo(k):
    return f'<svg viewBox="0 0 48 48" class="mk" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{LOGOS[k]}</g></svg>'


def vcard(v, k, big=False):
    im = IMG[v["img"]]
    pool = " · Piscina" if v["pool"] else ""
    return f'''<article class="vc{" big" if big else ""}" data-v="{v['id']}" data-town="{v['town']}" data-g="{v['g']}" data-pool="{int(v['pool'])}" data-p="{v['mid']}">
<div class="ph"><img src="{im[1]}" srcset="{im[1]} 640w, {im[0]} 1024w" sizes="(max-width:700px) 100vw, 33vw" alt="" loading="lazy" width="640" height="427"></div>
<div class="vb"><p class="loc">{e(v['town'])}</p><h3>{e(v['n'])}</h3><p class="muted">{e(v['t'])}</p>
<p class="sp">{v['g']} huéspedes · {v['b']} hab. · {v['ba']} baños{pool}</p>
<p class="vp"><span>desde <b>{v['low']} €</b> / noche</span><button type="button" class="btn sm ac pickv" data-v="{v['id']}">Ver fechas</button></p></div></article>'''


def booking(c):
    k = c["key"]
    vsel = "".join(f'<option value="{v}">{e(BYID[v]["n"])} · {e(BYID[v]["town"])}</option>' for v in c["villas"])
    one = len(c["villas"]) == 1
    cmp_box = '''<div class="cmp"><p class="ey">Reserva directa vs plataformas</p><div class="bars"><div><span>Reservando aquí</span><i class="b1"></i><b class="c-d">–</b></div><div><span>En plataformas (estimado)</span><i class="b2"></i><b class="c-p">–</b></div></div><p class="save">Ahorras <b class="c-s">–</b></p><p class="muted">Estimación orientativa: las plataformas suelen añadir entre un 12 % y un 18 % en comisiones de servicio.</p></div>''' if c["compare"] else ""
    return f"""<section class="sec bk" id="{k}-reservar"><div class="w bki">
<div><p class="ey">Disponibilidad</p><h2 class="d">Elige tus fechas</h2>
{'' if one else f'<label class="vs"><span>Alojamiento</span><select class="vsel">{vsel}</select></label>'}
<div class="cal"><div class="cal-h"><button type="button" class="prev" aria-label="Mes anterior">‹</button><b class="cal-m"></b><button type="button" class="next" aria-label="Mes siguiente">›</button></div>
<div class="cal-g"></div><p class="leg"><span class="l1"></span>Libre<span class="l2"></span>Ocupado<span class="l3"></span>Tu estancia</p><p class="muted rules"></p></div></div>
<aside class="sum"><h3 class="s-n"></h3><p class="muted s-dates">Elige llegada y salida en el calendario</p><dl class="sl"></dl><p class="tot"><span>Total</span><b>–</b></p><p class="muted dep"></p>
{cmp_box}
<label><span>Huéspedes</span><select class="gsel"></select></label>
<label><span>Nombre y email</span><input class="who" autocomplete="name"></label>
<button type="button" class="btn ac go" disabled>Elige fechas</button>
<div class="ok" hidden><p class="ck">✓</p><p class="okt"></p><p class="muted"><b>Esto es una web de ejemplo:</b> en tu web real el huésped pagaría online y las fechas se bloquearían también en Airbnb y Booking.</p></div></aside>
</div></section>"""


def guide(c):
    k = c["key"]
    lux = k == "lujo"
    tabs = [("Llegada", f'<ul class="gl"><li><b>Check-in</b> desde las 16:00 · <b>check-out</b> hasta las 10:00</li><li>{"Tu conserje te recibe en la villa y te enseña la casa." if lux else "Te enviamos el código de la caja de llaves el día antes por WhatsApp."}</li><li>Parking privado para 2 coches dentro de la parcela.</li><li>¿Llegas tarde? Sin problema, avísanos y lo organizamos.</li></ul>'),
            ("Wifi y casa", '<ul class="gl"><li><b>Red:</b> <code>VillaOlivo_5G</code></li><li><b>Contraseña:</b> <code class="pw">••••••••••</code> <button type="button" class="lnk reveal">Mostrar (solo huéspedes)</button></li><li>Aire acondicionado en todas las habitaciones · Calefacción por suelo radiante</li><li>Toallas de piscina en el armario del porche</li></ul>'),
            ("Normas", '<ul class="gl"><li>No se permiten fiestas ni eventos.</li><li>Horario de descanso de 23:00 a 8:00 (normativa municipal).</li><li>Niños en la piscina siempre acompañados de un adulto.</li><li>Mascotas bajo petición.</li></ul>'),
            ("Alrededores", '<ul class="gl near"><li><b>Playa de El Portet</b><span>600 m · 8 min a pie</span></li><li><b>Supermercado</b><span>1,2 km</span></li><li><b>Restaurantes del puerto</b><span>1,5 km</span></li><li><b>Mercadillo de los viernes</b><span>Centro de Moraira</span></li><li><b>Aeropuerto de Alicante</b><span>aprox. 1 h 10 min</span></li></ul>')]
    if lux:
        tabs.append(("Conserjería", '<ul class="gl near"><li><b>Chef privado</b><span>desde 90 €/pers.</span></li><li><b>Barco con patrón</b><span>desde 890 €/día</span></li><li><b>Traslado en Mercedes Clase V</b><span>desde 160 €</span></li><li><b>Masajes en la villa</b><span>desde 120 €</span></li><li><b>Compra antes de llegar</b><span>sin coste</span></li></ul>'))
    btns = "".join(f'<button type="button" class="gt{" on" if i == 0 else ""}" data-i="{i}">{e(t)}</button>' for i, (t, _) in enumerate(tabs))
    panes = "".join(f'<div class="gp" data-i="{i}"{"" if i == 0 else " hidden"}>{h}</div>' for i, (_, h) in enumerate(tabs))
    return f"""<section class="sec guide" id="{k}-guia"><div class="w gi">
<div><p class="ey">Guía del huésped</p><h2 class="d">Todo lo que necesitas, en tu móvil</h2><p class="sub">Sin carpetas de plástico ni mensajes a deshoras: la guía digital de la casa, siempre a mano. Los huéspedes la reciben con su reserva.</p></div>
<div class="gbox"><div class="gtabs">{btns}</div>{panes}</div></div></section>"""


def calc(c):
    k = c["key"]
    towns = "".join(f"<option>{t}</option>" for t in ["Moraira", "Jávea", "Calpe", "Benissa", "Dénia"])
    return f"""<section class="sec calc" id="{k}-calc"><div class="w ci">
<div><p class="ey">Calculadora para propietarios</p><h2 class="d">¿Cuánto podría generar tu casa?</h2><p class="sub">Mueve los datos y mira una estimación de ingresos anuales con nuestra gestión.</p>
<form class="cf" onsubmit="return false">
<div class="r2"><label><span>Zona</span><select name="town">{towns}</select></label><label><span>Dormitorios</span><select name="bed">{''.join(f'<option{" selected" if i == 3 else ""}>{i}</option>' for i in range(1, 7))}</select></label></div>
<div class="r2"><label><span>Piscina</span><select name="pool"><option value="1">Privada</option><option value="0.85">Comunitaria</option><option value="0.7">Sin piscina</option></select></label><label><span>Vistas</span><select name="view"><option value="1">Normales</option><option value="1.15">Vistas al mar</option><option value="1.3">Primera línea</option></select></label></div>
<label><span>Semanas al año disponibles para alquilar: <b class="wk">24</b></span><input type="range" name="weeks" min="8" max="44" value="24"></label>
<div class="plans"><label><input type="radio" name="plan" value="0.18" checked><span><b>Plan Básico · 18 %</b><small>Anuncios, precios, huéspedes</small></span></label><label><input type="radio" name="plan" value="0.25"><span><b>Plan Completo · 25 %</b><small>Todo incluido: limpieza, mantenimiento, check-in</small></span></label></div></form></div>
<div class="cres"><p class="ey">Estimación anual</p><p class="big c-net">–</p><p class="muted">ingresos netos para ti</p>
<dl class="cl"><div><dt>Ingresos brutos por alquiler</dt><dd class="c-gross">–</dd></div><div><dt>Noches ocupadas estimadas</dt><dd class="c-n">–</dd></div><div><dt>Precio medio por noche</dt><dd class="c-adr">–</dd></div><div><dt>Comisión de gestión</dt><dd class="c-fee">–</dd></div></dl>
<div class="months"></div><p class="muted">Estimación orientativa basada en precios habituales de la zona. No es una garantía de ingresos.</p>
<form class="lead" data-demo><input placeholder="Tu teléfono o email" required><button class="btn ac" type="submit">Quiero un estudio gratuito</button><p class="ok-msg" hidden><b>Esto es una web de ejemplo:</b> en tu web real este contacto te llegaría con los datos de la calculadora.</p></form></div>
</div></section>"""


def concept(c, first):
    k = c["key"]
    lz = "" if first else ' loading="lazy"'
    hero_img = {"propietario": "terrace", "agencia": "pool", "lujo": "living", "gestion": "newbuild"}[k]
    h, hs = IMG[hero_img]
    body = ""
    if k == "propietario":
        v = BYID["olivo"]
        gal = "".join(f'<img src="{IMG[x][1]}" srcset="{IMG[x][1]} 640w, {IMG[x][0]} 1024w" sizes="(max-width:700px) 50vw, 25vw" alt="" loading="lazy" width="640" height="427">' for x in ["living", "pool", "bedroom"])
        body += f"""<div class="facts w"><div><b>{v['g']}</b><span>huéspedes</span></div><div><b>{v['b']}</b><span>dormitorios</span></div><div><b>{v['ba']}</b><span>baños</span></div><div><b>Piscina</b><span>climatizada</span></div><div><b>600 m</b><span>a la playa</span></div></div>
<section class="sec story" id="propietario-story"><div class="w sti"><div><p class="ey">La casa</p><h2 class="d">Hola, somos Ana y Peter</h2><p class="sub">Construimos Villa Olivo para nuestra familia hace quince años. Cuando no estamos, nos gusta compartirla con familias que la cuiden como nosotros. Os recibimos en persona y estamos a un mensaje durante toda vuestra estancia.</p><p class="lic muted">Licencia turística: VT-000000-A (ficticia)</p></div><div class="gal">{gal}</div></div></section>"""
    elif k == "agencia":
        towns = sorted({BYID[x]["town"] for x in c["villas"]})
        body += f"""<section class="sec" id="{k}-villas"><div class="w"><div class="sh"><div><p class="ey">Nuestras casas</p><h2 class="d">{len(c['villas'])} alojamientos disponibles</h2></div>
<div class="flt"><select data-f="town"><option value="">Todas las zonas</option>{''.join(f'<option>{t}</option>' for t in towns)}</select><select data-f="g"><option value="">Huéspedes</option>{''.join(f'<option value="{g}">{g}+</option>' for g in [2, 4, 6, 8, 10])}</select><label class="chk"><input type="checkbox" data-f="pool">Con piscina</label></div></div>
<div class="vgrid">{''.join(vcard(BYID[x], k) for x in c['villas'])}</div><p class="empty muted" hidden>No hay alojamientos con esos filtros.</p></div></section>"""
    elif k == "lujo":
        body += f"""<section class="sec" id="{k}-villas"><div class="w"><p class="ey">La colección</p><h2 class="d">Tres casas, ninguna igual</h2><div class="lux">{''.join(vcard(BYID[x], k, True) for x in c['villas'])}</div></div></section>
<section class="sec svc"><div class="w"><p class="ey">Incluido en cada estancia</p><h2 class="d">Tu conserje, desde antes de llegar</h2><div class="svcs"><div><b>Conserje personal</b><span>Disponible 24 h por WhatsApp</span></div><div><b>Compra de bienvenida</b><span>La nevera llena a tu llegada</span></div><div><b>Limpieza diaria</b><span>Servicio de hotel en la villa</span></div><div><b>Experiencias</b><span>Barco, golf, bodegas, spa</span></div></div></div></section>"""
    else:
        body += f"""<section class="sec svc" id="{k}-servicios"><div class="w"><p class="ey">Qué hacemos por ti</p><h2 class="d">Gestión completa, con transparencia</h2><div class="svcs six"><div><b>Anuncios que venden</b><span>Fotografía profesional y textos en 4 idiomas</span></div><div><b>Precios dinámicos</b><span>Ajustamos el precio cada día según la demanda</span></div><div><b>Huéspedes 24/7</b><span>Mensajes, check-in y urgencias</span></div><div><b>Limpieza hotelera</b><span>Ropa de cama y toallas incluidas</span></div><div><b>Mantenimiento</b><span>Piscina, jardín y reparaciones</span></div><div><b>Licencias y trámites</b><span>Licencia turística y registro de viajeros</span></div></div></div></section>"""
        body += calc(c)
    if k != "gestion":
        body += booking(c)
    else:
        body += f"""<section class="sec bk"><div class="w"><p class="ey">Reservas directas</p><h2 class="d">Más reservas directas, menos comisiones</h2><p class="sub">Cada casa que gestionamos tiene su propia web de reservas. Así se ve para tus huéspedes:</p>
<div class="demo-links"><button type="button" class="btn ac" data-goto="propietario">Ver ejemplo: web de una villa</button><button type="button" class="btn ol" data-goto="agencia">Ver ejemplo: web con varias casas</button></div></div></section>"""
    if c["guide"]:
        body += guide(c)
    nav = {"propietario": [("La casa", "story"), ("Reservar", "reservar"), ("Guía", "guia")], "agencia": [("Casas", "villas"), ("Reservar", "reservar"), ("Guía", "guia")],
           "lujo": [("Colección", "villas"), ("Reservar", "reservar"), ("Conserjería", "guia")], "gestion": [("Servicios", "servicios"), ("Calculadora", "calc")]}[k]
    navh = "".join(f'<a href="#{k}-{a}">{t}</a>' for t, a in nav)
    cta = (f"#{k}-calc", "Calcular ingresos") if k == "gestion" else (f"#{k}-reservar", "Ver disponibilidad")
    cfg = e(json.dumps({"villas": {x: BYID[x] for x in c["villas"]}, "key": k}, ensure_ascii=False))
    return f"""<div class="cx" data-c="{k}" data-cfg="{cfg}"{"" if first else " hidden"}>
<header class="hd"><div class="w hdi"><a href="#" class="logo">{logo(k)}<span class="lt"><b>PureGrid</b><small>{e(c['sub'])}</small></span></a>
<nav class="nav">{navh}</nav><a class="btn ac sm" href="{cta[0]}">{cta[1]}</a></div></header>
<section class="hero"><img src="{h}" srcset="{hs} 640w, {h} 1024w" sizes="100vw" alt="" width="1024" height="683"{lz}{' fetchpriority="high"' if first else ''}>
<div class="w hc"><p class="ey">{e(c['ey'])}</p><h1 class="d">{e(c['h1'])}</h1><p class="lead">{e(c['lead'])}</p><div class="hb"><a class="btn ac" href="{cta[0]}">{cta[1]}</a></div></div></section>
{body}
<footer class="ft"><div class="w"><a href="#" class="logo">{logo(k)}<span class="lt"><b>PureGrid</b><small>{e(c['sub'])}</small></span></a>
<p>© PureGrid {e(c['sub'])} — negocio ficticio. Web de ejemplo diseñada por <a href="/">PureGrid</a> · <a href="/#ejemplos">Ver más ejemplos</a></p></div></footer>
</div>"""


CSS = r"""
@font-face{font-family:Manrope;src:url(/ejemplos/fonts/manrope-latin-400-normal.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:Manrope;src:url(/ejemplos/fonts/manrope-latin-600-normal.woff2) format("woff2");font-weight:600 700;font-display:swap}
@font-face{font-family:Manrope;src:url(/ejemplos/fonts/manrope-latin-800-normal.woff2) format("woff2");font-weight:800;font-display:swap}
@font-face{font-family:"Cormorant Garamond";src:url(/ejemplos/fonts/cormorant-garamond-latin-500-normal.woff2) format("woff2");font-weight:500;font-display:swap}
@font-face{font-family:"Cormorant Garamond";src:url(/ejemplos/fonts/cormorant-garamond-latin-500-italic.woff2) format("woff2");font-style:italic;font-weight:500;font-display:swap}
@font-face{font-family:Fraunces;src:url(/ejemplos/fonts/fraunces-latin-500-normal.woff2) format("woff2");font-weight:500;font-display:swap}
:root,[data-c=propietario]{--bg:#f7f3ec;--sf:#fffdf8;--alt:#ede6d8;--ink:#2f3528;--mu:#6d6d5e;--ln:#e0d8c6;--accent:#4a5a3c;--a2:#c79a5b;--onac:#fff;--disp:Fraunces,Georgia,serif;--dw:500;--dls:-.02em;--r:16px;--rb:999px}
[data-c=agencia]{--bg:#f5f8fb;--sf:#fff;--alt:#e7eef5;--ink:#123a5a;--mu:#5a7187;--ln:#dbe5ee;--accent:#2f8fd8;--a2:#2f8fd8;--onac:#fff;--disp:Manrope,system-ui,sans-serif;--dw:800;--dls:-.035em;--r:14px;--rb:10px}
[data-c=lujo]{--bg:#0d0f10;--sf:#15181a;--alt:#111415;--ink:#ece6da;--mu:#9a958b;--ln:#272b2e;--accent:#c6a36a;--a2:#c6a36a;--onac:#0d0f10;--disp:"Cormorant Garamond",Georgia,serif;--dw:500;--dls:0;--r:0px;--rb:0px;color-scheme:dark}
[data-c=gestion]{--bg:#f4f6f2;--sf:#fff;--alt:#e6ece3;--ink:#2c4a3e;--mu:#5e7068;--ln:#d9e2d6;--accent:#e07a3f;--a2:#2c4a3e;--onac:#fff;--disp:Manrope,system-ui,sans-serif;--dw:800;--dls:-.04em;--r:18px;--rb:999px}
*{box-sizing:border-box;margin:0;padding:0}html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{font-family:Manrope,system-ui,sans-serif;background:var(--bg);color:var(--ink);line-height:1.6;-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%;height:auto}a{color:inherit;text-decoration:none}button,input,select{font:inherit;color:inherit}[hidden]{display:none!important}
.w{max-width:1180px;margin:0 auto;padding:0 22px}
.d{font-family:var(--disp);font-weight:var(--dw);letter-spacing:var(--dls);line-height:1.05}[data-c=lujo] h1.d,[data-c=lujo] h2.d{font-style:italic}
.ey{font-size:.7rem;font-weight:700;letter-spacing:.22em;text-transform:uppercase;color:var(--a2)}
.muted{color:var(--mu);font-size:.86rem}.sub{color:var(--mu);margin-top:12px;max-width:540px}
.demo{background:#0b0b0b;color:#eee7dc;font-size:.76rem;text-align:center;padding:7px 14px}.demo a{color:#e6cf9d;font-weight:700;text-decoration:underline}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;background:var(--ink);color:var(--bg);padding:14px 24px;font-size:.84rem;font-weight:700;border-radius:var(--rb);border:1px solid transparent;cursor:pointer;transition:transform .2s}
.btn:hover{transform:translateY(-1px)}.btn.ac{background:var(--accent);color:var(--onac)}.btn.ol{background:transparent;color:var(--ink);border-color:currentColor}.btn.sm{padding:9px 14px;font-size:.76rem}.btn:disabled{opacity:.45;cursor:not-allowed;transform:none}
.lnk{background:none;border:0;text-decoration:underline;color:var(--accent);cursor:pointer;font-size:.84rem}
.hd{position:sticky;top:0;z-index:40;background:color-mix(in srgb,var(--bg) 90%,transparent);backdrop-filter:blur(12px);border-bottom:1px solid var(--ln)}
.hdi{display:flex;align-items:center;justify-content:space-between;gap:20px;height:70px}
.logo{display:flex;align-items:center;gap:10px}.mk{width:38px;height:38px;flex:none;color:var(--accent)}[data-c=lujo] .mk{color:var(--accent)}
.lt{display:flex;flex-direction:column;line-height:1}.lt b{font-family:var(--disp);font-weight:var(--dw);font-size:1.12rem;letter-spacing:.14em;text-transform:uppercase}.lt small{font-size:.6rem;font-weight:700;letter-spacing:.3em;text-transform:uppercase;color:var(--a2);margin-top:4px}
.nav{display:flex;gap:26px;font-size:.86rem;font-weight:600}.nav a{color:var(--mu)}.nav a:hover{color:var(--ink)}
.hero{position:relative;min-height:min(84vh,740px);display:flex;align-items:flex-end;color:#fff;overflow:hidden}.hero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero:after{content:"";position:absolute;inset:0;background:linear-gradient(to top,rgba(0,0,0,.72),rgba(0,0,0,.12) 60%)}
[data-c=gestion] .hero:after{background:linear-gradient(to right,rgba(20,38,31,.88),rgba(20,38,31,.2))}[data-c=gestion] .hero{align-items:center}
.hc{position:relative;z-index:1;padding:110px 22px 60px;width:100%}.hc .ey{color:#fff;opacity:.85}.hc h1{font-size:clamp(2.4rem,6vw,4.6rem);max-width:16ch;margin:14px 0 16px}.lead{max-width:560px;font-size:1.06rem;opacity:.9}.hb{margin-top:26px}
[data-c=lujo] .hc h1{font-size:clamp(2.8rem,7vw,5.4rem)}
.facts{display:grid;grid-template-columns:repeat(5,1fr);gap:1px;background:var(--ln);border:1px solid var(--ln);border-radius:var(--r);overflow:hidden;margin-top:-40px;position:relative;z-index:2;padding:0}
.facts div{background:var(--sf);padding:18px;text-align:center}.facts b{display:block;font-family:var(--disp);font-size:1.4rem;font-weight:var(--dw)}.facts span{font-size:.78rem;color:var(--mu)}
.sec{padding:80px 0}h2.d{font-size:clamp(1.9rem,4.4vw,3rem);margin-top:10px}
.sti{display:grid;grid-template-columns:.9fr 1.1fr;gap:56px;align-items:center}.lic{margin-top:18px}
.gal{display:grid;grid-template-columns:1fr 1fr;gap:10px}.gal img{border-radius:calc(var(--r)*.7);aspect-ratio:4/3;object-fit:cover;width:100%}.gal img:first-child{grid-column:1/-1;aspect-ratio:16/8}
.sh{display:flex;justify-content:space-between;align-items:flex-end;gap:20px;flex-wrap:wrap;margin-bottom:26px}
.flt{display:flex;flex-wrap:wrap;gap:8px;align-items:center}.flt select{width:auto}.chk{display:flex;align-items:center;gap:6px;font-weight:600;font-size:.86rem}.chk input{width:16px;height:16px;accent-color:var(--accent)}
.vgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
.vc{background:var(--sf);border:1px solid var(--ln);border-radius:var(--r);overflow:hidden;display:flex;flex-direction:column}.vc .ph{aspect-ratio:3/2;overflow:hidden}.vc .ph img{width:100%;height:100%;object-fit:cover;transition:transform .6s}.vc:hover .ph img{transform:scale(1.04)}
.vb{padding:18px 20px 20px;display:flex;flex-direction:column;gap:4px;flex:1}.loc{font-size:.74rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--a2)}
.vc h3{font-family:var(--disp);font-weight:var(--dw);letter-spacing:var(--dls);font-size:1.4rem;line-height:1.2}.sp{font-size:.82rem;color:var(--mu);margin-top:4px}
.vp{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-top:auto;padding-top:14px;border-top:1px solid var(--ln)}.vp b{font-size:1.1rem}
.lux{display:grid;gap:40px;margin-top:34px}.vc.big{flex-direction:row;border:0;background:transparent}.vc.big .ph{flex:1.3;aspect-ratio:16/10}.vc.big .vb{flex:1;padding:30px 0 30px 40px;justify-content:center}.vc.big:nth-child(2){flex-direction:row-reverse}.vc.big:nth-child(2) .vb{padding:30px 40px 30px 0}
.vc.big h3{font-size:2.6rem;font-style:italic}.vc.big .vp{margin-top:20px}
.svc{background:var(--alt)}.svcs{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:30px}.svcs.six{grid-template-columns:repeat(3,1fr)}.svcs div{background:var(--sf);border:1px solid var(--ln);border-radius:var(--r);padding:22px}.svcs b{display:block;font-family:var(--disp);font-weight:var(--dw);font-size:1.2rem;margin-bottom:4px}.svcs span{color:var(--mu);font-size:.88rem}
.bk{background:var(--alt)}[data-c=propietario] .bk,[data-c=lujo] .bk{background:var(--bg);border-top:1px solid var(--ln)}
.bki{display:grid;grid-template-columns:1fr 380px;gap:40px;align-items:start}
.vs{display:block;margin:18px 0 0;max-width:360px}
label>span{display:block;font-size:.66rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--mu);margin-bottom:6px}
select,input{border:1px solid var(--ln);background:var(--sf);border-radius:calc(var(--r)*.5);padding:11px 12px;outline:none;width:100%}input[type=range]{padding:0;border:0;accent-color:var(--accent)}
.cal{background:var(--sf);border:1px solid var(--ln);border-radius:var(--r);padding:18px;margin-top:20px}.cal-h{display:flex;justify-content:space-between;align-items:center;margin-bottom:12px}.cal-h b{text-transform:capitalize}
.cal-h button{width:34px;height:34px;border-radius:50%;border:1px solid var(--ln);background:var(--bg);cursor:pointer;font-size:1.1rem}.cal-h button:disabled{opacity:.3}
.cal-g{display:grid;grid-template-columns:repeat(7,1fr);gap:4px}.dn{font-size:.66rem;font-weight:700;text-transform:uppercase;color:var(--mu);text-align:center;padding-bottom:4px}
.cd{aspect-ratio:1.1;border:0;border-radius:8px;font-weight:700;font-size:.86rem;cursor:pointer;background:var(--bg);display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1.1}
.cd small{font-size:.6rem;font-weight:600;color:var(--mu)}.cd.bk2{background:repeating-linear-gradient(45deg,var(--alt),var(--alt) 4px,transparent 4px,transparent 8px);color:var(--mu);text-decoration:line-through;cursor:not-allowed}.cd.bk2 small{visibility:hidden}
.cd.past{opacity:.35;cursor:not-allowed}.cd.in{background:color-mix(in srgb,var(--accent) 22%,var(--sf))}.cd.s,.cd.e{background:var(--accent);color:var(--onac)}.cd.s small,.cd.e small{color:inherit}
.leg{display:flex;flex-wrap:wrap;align-items:center;gap:6px 12px;font-size:.74rem;color:var(--mu);margin-top:12px}.leg span{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:-6px;border:1px solid var(--ln)}.l2{background:repeating-linear-gradient(45deg,var(--alt),var(--alt) 2px,transparent 2px,transparent 4px)}.l3{background:var(--accent)}
.rules{margin-top:8px}
.sum{position:sticky;top:90px;background:var(--sf);border:1px solid var(--ln);border-radius:var(--r);padding:24px;display:grid;gap:12px;box-shadow:0 20px 40px -30px rgba(0,0,0,.4)}
.sum h3{font-family:var(--disp);font-weight:var(--dw);font-size:1.5rem;line-height:1.15}.sl{display:grid;gap:6px;font-size:.88rem}.sl div{display:flex;justify-content:space-between;gap:10px}.sl dt{color:var(--mu)}.sl dd{font-weight:600}
.tot{display:flex;justify-content:space-between;align-items:baseline;border-top:1px solid var(--ln);padding-top:12px}.tot b{font-size:1.6rem;font-family:var(--disp);font-weight:var(--dw)}
.cmp{background:var(--alt);border-radius:calc(var(--r)*.7);padding:16px;display:grid;gap:10px}.bars{display:grid;gap:8px}.bars div{display:grid;grid-template-columns:1fr auto;gap:2px 10px;font-size:.8rem;align-items:center}.bars span{grid-column:1/-1;color:var(--mu)}
.bars i{display:block;height:10px;border-radius:9px;background:var(--accent);transition:width .4s}.bars .b2{background:#c9c3b8}.bars b{font-size:.86rem}.save{font-weight:700}.save b{color:var(--accent);font-size:1.15rem}
.err{outline:2px solid var(--accent)}.ok{text-align:center}.ck{width:46px;height:46px;border-radius:50%;background:var(--accent);color:var(--onac);display:grid;place-items:center;margin:0 auto 10px;font-weight:800}.okt{font-family:var(--disp);font-size:1.15rem;margin-bottom:8px}
.ok-msg{background:var(--alt);padding:12px;border-radius:10px;font-size:.84rem}
.guide{border-top:1px solid var(--ln)}.gi{display:grid;grid-template-columns:.9fr 1.1fr;gap:56px;align-items:start}
.gbox{background:var(--sf);border:1px solid var(--ln);border-radius:var(--r);overflow:hidden}.gtabs{display:flex;overflow-x:auto;border-bottom:1px solid var(--ln);scrollbar-width:none}
.gt{border:0;background:none;padding:14px 18px;font-weight:700;font-size:.86rem;color:var(--mu);cursor:pointer;border-bottom:2px solid transparent;white-space:nowrap}.gt.on{color:var(--ink);border-color:var(--accent)}
.gp{padding:22px}.gl{list-style:none;display:grid;gap:10px}.gl li{padding-left:18px;position:relative}.gl li:before{content:"";position:absolute;left:0;top:11px;width:8px;height:2px;background:var(--a2)}
.gl code{background:var(--alt);padding:2px 8px;border-radius:6px;font-size:.9rem}.near li{display:flex;justify-content:space-between;gap:10px;border-bottom:1px dashed var(--ln);padding-bottom:8px}.near span{color:var(--mu);font-size:.86rem;text-align:right}
.calc{background:var(--alt)}.ci{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:start}.cf{display:grid;gap:16px;margin-top:26px}.r2{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.plans{display:grid;gap:8px}.plans label{display:flex;gap:12px;align-items:center;background:var(--sf);border:1px solid var(--ln);border-radius:calc(var(--r)*.6);padding:14px;cursor:pointer}.plans input{width:18px;height:18px;accent-color:var(--accent)}.plans small{display:block;color:var(--mu);font-size:.8rem}.plans label:has(input:checked){border-color:var(--accent);box-shadow:inset 0 0 0 1px var(--accent)}
.plans span{text-transform:none!important;letter-spacing:0!important;font-size:.92rem!important;color:var(--ink)!important;margin:0!important;font-weight:400!important}
.cres{background:var(--ink);color:var(--bg);border-radius:var(--r);padding:30px;position:sticky;top:90px}.cres .ey{color:var(--accent)}.cres .muted{color:color-mix(in srgb,var(--bg) 65%,transparent)}
.big{font-family:var(--disp);font-weight:var(--dw);font-size:3.6rem;line-height:1;margin-top:8px;letter-spacing:-.04em}
.cl{display:grid;gap:8px;margin:22px 0;font-size:.9rem}.cl div{display:flex;justify-content:space-between;border-bottom:1px solid color-mix(in srgb,var(--bg) 20%,transparent);padding-bottom:8px}.cl dt{opacity:.75}
.months{display:grid;grid-template-columns:repeat(12,1fr);gap:4px;align-items:end;height:90px;margin-bottom:6px}.months i{display:block;background:var(--accent);border-radius:4px 4px 0 0;position:relative;transition:height .4s}.months i:after{content:attr(data-m);position:absolute;bottom:-18px;left:0;right:0;text-align:center;font-size:.6rem;font-style:normal;opacity:.6}
.months+p{margin-top:24px}.lead{display:flex;gap:8px;flex-wrap:wrap;margin-top:18px}.lead input{flex:1;min-width:180px}.lead .ok-msg{width:100%;color:var(--ink)}
.demo-links{display:flex;flex-wrap:wrap;gap:12px;margin-top:24px}
.ft{border-top:1px solid var(--ln);padding:34px 0 100px;background:var(--alt)}.ft p{font-size:.8rem;color:var(--mu);margin-top:14px}.ft p a{text-decoration:underline}
.fab{position:fixed;right:16px;bottom:16px;z-index:50;background:#25d366;color:#fff;border-radius:999px;padding:13px 18px;font-weight:700;font-size:.84rem;box-shadow:0 8px 24px rgba(0,0,0,.2);display:flex;align-items:center;gap:8px}.fab .wa{width:18px;height:18px}
.tsw{position:fixed;left:16px;bottom:16px;z-index:60}
.tsw-btn{display:flex;align-items:center;gap:10px;background:#0b0b0b;color:#f3efe8;border:1px solid #333;border-radius:999px;padding:12px 18px;font-weight:700;font-size:.82rem;cursor:pointer;box-shadow:0 10px 30px rgba(0,0,0,.3)}
.tsw-btn .dot{width:14px;height:14px;border-radius:50%;background:conic-gradient(#4a5a3c 0 25%,#2f8fd8 0 50%,#c6a36a 0 75%,#e07a3f 0)}
.tsw-p{position:absolute;left:0;bottom:56px;width:310px;background:#0b0b0b;color:#f3efe8;border-radius:16px;padding:14px;box-shadow:0 20px 50px rgba(0,0,0,.45);display:grid;gap:6px;opacity:0;transform:translateY(8px);pointer-events:none;transition:opacity .2s,transform .2s}
.tsw.open .tsw-p,.tsw:hover .tsw-p{opacity:1;transform:none;pointer-events:auto}
.tsw-h{font-weight:700;font-size:.9rem;padding:4px 6px 8px}.tsw-h small{display:block;font-weight:400;opacity:.65;font-size:.76rem;margin-top:2px}
.tsw-p button{display:flex;align-items:center;gap:12px;background:transparent;border:1px solid transparent;border-radius:10px;padding:9px 10px;cursor:pointer;text-align:left;color:inherit}
.tsw-p button:hover{background:#1f1f22}.tsw-p button[aria-pressed=true]{border-color:#e6cf9d;background:#1f1f22}
.sw{display:flex;flex:none}.sw i{width:18px;height:18px;border-radius:50%;border:2px solid #0b0b0b;margin-left:-6px}.sw i:first-child{margin-left:0}
.tn b{display:block;font-size:.86rem}.tn small{font-size:.74rem;opacity:.65}
@media (max-width:960px){.nav{display:none}.sti,.bki,.gi,.ci{grid-template-columns:1fr;gap:30px}.sum,.cres{position:static}.vgrid{grid-template-columns:1fr 1fr}.svcs,.svcs.six{grid-template-columns:1fr 1fr}.facts{grid-template-columns:repeat(3,1fr)}
.vc.big,.vc.big:nth-child(2){flex-direction:column}.vc.big .vb,.vc.big:nth-child(2) .vb{padding:20px 0}}
@media (max-width:600px){.sec{padding:56px 0}.vgrid,.svcs,.svcs.six,.r2{grid-template-columns:1fr}.facts{grid-template-columns:repeat(2,1fr);margin-top:-24px}.big{font-size:2.8rem}.vc.big h3{font-size:2rem}.cd small{display:none}
.tsw-btn{padding:11px 14px;font-size:.76rem}.fab span{display:none}.fab{padding:13px}.tsw-p{width:min(310px,calc(100vw - 32px))}}
@media (prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
"""

JS = r"""
(function(){
var root=document.documentElement,KEY='pg-vi-tipo',blocks=[].slice.call(document.querySelectorAll('.cx'));
function show(k){if(!blocks.some(function(b){return b.dataset.c===k}))k=blocks[0].dataset.c;blocks.forEach(function(b){b.hidden=b.dataset.c!==k});root.dataset.c=k;try{localStorage.setItem(KEY,k)}catch(_){}
document.querySelectorAll('.tsw-p button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.k===k?'true':'false')})}
var sw=document.getElementById('tsw'),btn=sw.querySelector('.tsw-btn');
btn.addEventListener('click',function(){var o=sw.classList.toggle('open');btn.setAttribute('aria-expanded',o)});
sw.querySelectorAll('.tsw-p button').forEach(function(b){b.addEventListener('click',function(){show(b.dataset.k);window.scrollTo({top:0})})});
document.addEventListener('click',function(ev){if(!sw.contains(ev.target)){sw.classList.remove('open');btn.setAttribute('aria-expanded','false')}});
document.querySelectorAll('[data-goto]').forEach(function(b){b.addEventListener('click',function(){show(b.dataset.goto);window.scrollTo({top:0})})});
function eur(v){return Math.round(v).toLocaleString('es-ES')+' €'}
function hash(s){var h=0;for(var i=0;i<s.length;i++)h=(h*31+s.charCodeAt(i))|0;return Math.abs(h)}
var MN=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'],MS=['E','F','M','A','M','J','J','A','S','O','N','D'];
function season(d){var m=d.getMonth()+1;return (m===7||m===8)?'high':(m>=4&&m<=10)?'mid':'low'}
function minN(d){return season(d)==='high'?7:season(d)==='mid'?4:3}
blocks.forEach(function(cx){
 var cfg=JSON.parse(cx.dataset.cfg),ids=Object.keys(cfg.villas);
 // filters (agencia)
 var flt=cx.querySelector('.flt');if(flt){var st={};flt.addEventListener('change',function(){flt.querySelectorAll('[data-f]').forEach(function(el){st[el.dataset.f]=el.type==='checkbox'?el.checked:el.value});var n=0;
  cx.querySelectorAll('.vc').forEach(function(v){var ok=(!st.town||v.dataset.town===st.town)&&(!st.g||+v.dataset.g>=+st.g)&&(!st.pool||v.dataset.pool==='1');v.hidden=!ok;if(ok)n++});cx.querySelector('.empty').hidden=n>0})}
 // guide tabs
 cx.querySelectorAll('.gt').forEach(function(t){t.addEventListener('click',function(){cx.querySelectorAll('.gt').forEach(function(x){x.classList.toggle('on',x===t)});cx.querySelectorAll('.gp').forEach(function(p){p.hidden=p.dataset.i!==t.dataset.i})})});
 var rv=cx.querySelector('.reveal');if(rv)rv.addEventListener('click',function(){cx.querySelector('.pw').textContent='Olivo2027!';rv.outerHTML='<small class="muted">(en la web real, solo visible con el código de reserva)</small>'});
 // booking
 var bk=cx.querySelector('.bki');
 if(bk){var vid=ids[0],ci=null,co=null,today=new Date();today.setHours(0,0,0,0);var view=new Date(today.getFullYear(),today.getMonth(),1),minView=new Date(view),grid=cx.querySelector('.cal-g');
  var vsel=cx.querySelector('.vsel'),gsel=cx.querySelector('.gsel'),go=cx.querySelector('.go');
  function V(){return cfg.villas[vid]}
  function rate(d){var v=V();return v[season(d)]}
  function booked(d){return hash(vid+Math.floor((d-new Date(2026,0,1))/864e5/4))%10<3}
  function key(d){return d.getTime()}
  function cal(){cx.querySelector('.cal-m').textContent=MN[view.getMonth()]+' '+view.getFullYear();cx.querySelector('.prev').disabled=view<=minView;
   grid.innerHTML=['L','M','X','J','V','S','D'].map(function(x){return '<span class="dn">'+x+'</span>'}).join('');
   var first=(view.getDay()+6)%7;for(var i=0;i<first;i++)grid.appendChild(document.createElement('span'));
   var days=new Date(view.getFullYear(),view.getMonth()+1,0).getDate();
   for(var dd=1;dd<=days;dd++){var d=new Date(view.getFullYear(),view.getMonth(),dd),b=document.createElement('button');b.type='button';
    var past=d<today,bkd=!past&&booked(d),cls='cd'+(past?' past':bkd?' bk2':'');
    if(ci&&key(d)===key(ci))cls+=' s';if(co&&key(d)===key(co))cls+=' e';if(ci&&co&&d>ci&&d<co)cls+=' in';
    b.className=cls;b.disabled=past||(bkd&&!(ci&&!co&&d>ci));b.innerHTML=dd+'<small>'+rate(d)+'€</small>';
    (function(d){b.addEventListener('click',function(){pick(d)})})(d);grid.appendChild(b)}
   cx.querySelector('.rules').textContent='Estancia mínima: 3 noches en invierno, 4 en primavera y otoño, 7 en julio y agosto.'}
  function freeBetween(a,b){for(var d=new Date(a);d<b;d.setDate(d.getDate()+1))if(booked(d))return false;return true}
  function pick(d){if(!ci||co||d<=ci){ci=d;co=null}else{var n=Math.round((d-ci)/864e5);if(!freeBetween(ci,d)){ci=d;co=null}else if(n<minN(ci)){var m=new Date(ci);m.setDate(m.getDate()+minN(ci));if(freeBetween(ci,m))co=m;else{ci=d;co=null}}else co=d}cal();price()}
  function price(){var v=V();cx.querySelector('.s-n').textContent=v.n+' · '+v.town;gsel.innerHTML='';for(var g=1;g<=v.g;g++){var o=document.createElement('option');o.textContent=g+(g===1?' huésped':' huéspedes');if(g===Math.min(4,v.g))o.selected=true;gsel.appendChild(o)}
   var sl=cx.querySelector('.sl'),cmp=cx.querySelector('.cmp');
   if(!ci||!co){sl.innerHTML='<div><dt>Precio por noche</dt><dd>desde '+v.low+' €</dd></div><div><dt>Limpieza final</dt><dd>'+v.clean+' €</dd></div>';cx.querySelector('.tot b').textContent='–';cx.querySelector('.dep').textContent='Fianza reembolsable: '+eur(v.dep);cx.querySelector('.s-dates').textContent=ci?'Ahora elige el día de salida':'Elige llegada y salida en el calendario';go.disabled=true;go.textContent='Elige fechas';if(cmp)cmp.style.opacity=.5;return}
   var n=0,sum=0;for(var d=new Date(ci);d<co;d.setDate(d.getDate()+1)){n++;sum+=rate(d)}var tot=sum+v.clean;
   var f={weekday:'short',day:'numeric',month:'short'};cx.querySelector('.s-dates').textContent=ci.toLocaleDateString('es-ES',f)+' → '+co.toLocaleDateString('es-ES',f)+' · '+n+' noches';
   sl.innerHTML='<div><dt>'+n+' noches (media '+Math.round(sum/n)+' €)</dt><dd>'+eur(sum)+'</dd></div><div><dt>Limpieza final</dt><dd>'+v.clean+' €</dd></div><div><dt>Comisión de reserva</dt><dd>0 €</dd></div>';
   cx.querySelector('.tot b').textContent=eur(tot);cx.querySelector('.dep').textContent='Fianza reembolsable aparte: '+eur(v.dep)+' · Pago: 30 % al reservar';
   if(cmp){var plat=tot*1.15;cmp.style.opacity=1;cx.querySelector('.c-d').textContent=eur(tot);cx.querySelector('.c-p').textContent=eur(plat);cx.querySelector('.c-s').textContent=eur(plat-tot);cx.querySelector('.b1').style.width=(tot/plat*100)+'%';cx.querySelector('.b2').style.width='100%'}
   go.disabled=false;go.textContent='Reservar · '+eur(tot);go._t=tot;go._n=n}
  cx.querySelector('.prev').addEventListener('click',function(){view.setMonth(view.getMonth()-1);cal()});cx.querySelector('.next').addEventListener('click',function(){view.setMonth(view.getMonth()+1);cal()});
  function setV(id){vid=id;ci=co=null;if(vsel)vsel.value=id;cal();price()}
  if(vsel)vsel.addEventListener('change',function(){setV(vsel.value)});
  cx.querySelectorAll('.pickv').forEach(function(b){b.addEventListener('click',function(){setV(b.dataset.v);cx.querySelector('[id$=-reservar]').scrollIntoView({behavior:'smooth'})})});
  go.addEventListener('click',function(){var w=cx.querySelector('.who');if(!w.value.trim()){w.classList.add('err');w.focus();return}w.classList.remove('err');
   var ok=cx.querySelector('.sum .ok'),f={day:'numeric',month:'long'};ok.querySelector('.okt').textContent=V().n+' · '+ci.toLocaleDateString('es-ES',f)+' – '+co.toLocaleDateString('es-ES',f)+' · '+gsel.value+' · '+eur(go._t);
   [].forEach.call(ok.parentNode.children,function(ch){if(ch!==ok&&!ch.classList.contains('s-n'))ch.hidden=true});ok.hidden=false});
  cal();price()}
 // owner calculator
 var cf=cx.querySelector('.cf');if(cf){var ADR={'Moraira':210,'Jávea':200,'Calpe':170,'Benissa':175,'Dénia':165},SEAS=[.35,.35,.45,.6,.7,.9,1.45,1.6,.95,.65,.4,.45],OCC=[.35,.35,.45,.6,.65,.8,.95,.97,.8,.6,.4,.45];
  function run(){var v=function(n){return cf.querySelector('[name='+n+']')},bed=+v('bed').value,base=ADR[v('town').value]*(0.55+bed*0.15)*(+v('pool').value)*(+v('view').value),weeks=+v('weeks').value,plan=+cf.querySelector('[name=plan]:checked').value;
   cf.querySelector('.wk').textContent=weeks;var order=[7,6,8,5,9,4,3,10,2,11,0,1],avail=new Array(12).fill(0),left=weeks*7;
   order.forEach(function(m){var take=Math.min(left,30);avail[m]=take;left-=take});
   var nights=0,gross=0,per=[];for(var m=0;m<12;m++){var n=avail[m]*OCC[m],g=n*base*SEAS[m];nights+=n;gross+=g;per.push(g)}
   var fee=gross*plan,net=gross-fee,mx=Math.max.apply(null,per)||1;
   cx.querySelector('.c-net').textContent=eur(net);cx.querySelector('.c-gross').textContent=eur(gross);cx.querySelector('.c-n').textContent=Math.round(nights);cx.querySelector('.c-adr').textContent=eur(nights?gross/nights:0);cx.querySelector('.c-fee').textContent='− '+eur(fee);
   cx.querySelector('.months').innerHTML=per.map(function(g,i){return '<i data-m="'+MS[i]+'" style="height:'+Math.max(3,g/mx*100)+'%"></i>'}).join('')}
  cf.addEventListener('input',run);cf.addEventListener('change',run);run()}
 cx.querySelectorAll('form[data-demo]').forEach(function(f){f.addEventListener('submit',function(ev){ev.preventDefault();f.querySelector('.ok-msg').hidden=false})});
});
var start=null;try{start=new URLSearchParams(location.search).get('tipo')||localStorage.getItem(KEY)}catch(_){}show(start||blocks[0].dataset.c);
})();
"""


def page():
    blocks = "".join(concept(c, i == 0) for i, c in enumerate(C))
    opts = "".join(f'<button type="button" data-k="{c["key"]}" aria-pressed="false"><span class="sw">{"".join(f"<i style=background:{x}></i>" for x in c["sw"])}</span><span class="tn"><b>{e(c["label"])}</b><small>{e(c["hint"])}</small></span></button>' for c in C)
    ld = {"@context": "https://schema.org", "@type": "VacationRental", "name": "Villa Olivo (ejemplo)", "address": {"@type": "PostalAddress", "addressLocality": "Moraira", "addressRegion": "Alicante", "addressCountry": "ES"}}
    return f"""<!doctype html>
<html lang="es" data-c="propietario">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Ejemplo de web de alquiler vacacional: reserva directa, guía del huésped y calculadora para propietarios | PureGrid</title>
<meta name="description" content="Ejemplo de web para villas y alquiler vacacional en la Costa Blanca: calendario de disponibilidad con precios, reserva directa sin comisiones, guía digital del huésped y calculadora de ingresos para propietarios.">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<script>try{{var c=new URLSearchParams(location.search).get('tipo')||localStorage.getItem('pg-vi-tipo');if(c)document.documentElement.dataset.c=c}}catch(_){{}}</script>
<link rel="preload" as="font" type="font/woff2" href="/ejemplos/fonts/manrope-latin-400-normal.woff2" crossorigin>
<link rel="stylesheet" href="{BASE}/vi.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head><body>
<div class="demo">Web de ejemplo creada por <a href="/">PureGrid</a> · Negocios ficticios · <a href="{e(DEMO_WA)}" target="_blank" rel="noopener">Quiero una web así</a></div>
{blocks}
<div class="tsw" id="tsw"><button type="button" class="tsw-btn" aria-expanded="false" aria-controls="tsw-p"><span class="dot"></span>Cambiar negocio</button>
<div class="tsw-p" id="tsw-p" role="dialog" aria-label="Tipos de alquiler vacacional"><p class="tsw-h">Cuatro negocios de alquiler, una base<small>Cambia de tipo y mira cómo cambian las casas, las reservas y el estilo.</small></p>{opts}</div></div>
<a class="fab" href="{e(DEMO_WA)}" target="_blank" rel="noopener">{WA_ICON}<span>Quiero una web así</span></a>
<script src="{BASE}/vi.js" defer></script>
</body></html>"""


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "vi.css").write_text(" ".join(CSS.split()), encoding="utf-8")
    (OUT / "vi.js").write_text(JS.strip(), encoding="utf-8")
    (OUT / "index.html").write_text(page(), encoding="utf-8")
    print("villas built")


if __name__ == "__main__":
    main()
