"""PureGrid Clinic example: beauty salon / hair & barber / physio, switchable live.

Output: public/ejemplos/clinica/index.html (+ cl.css, cl.js)
Run:    python3 tools/build_clinic.py
Features: booking with professional, price list with durations, treatment finder quiz, gift vouchers.
"""
import html, json, pathlib, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "public" / "ejemplos" / "clinica"
BASE = "/ejemplos/clinica"
e = lambda s: html.escape(str(s), quote=True)
DEMO_WA = "https://wa.me/34625086391?text=" + urllib.parse.quote("Hola Lachlan, he visto el ejemplo de clínica/salón de PureGrid y quiero una web así.")
IMG = {k: (f"/ejemplos/img/{k}.webp", f"/ejemplos/img/{k}-sm.webp") for k in ("clinic", "cl_hair", "cl_physio")}

C = [
    dict(key="belleza", sub="Beauty", label="Salón de belleza", hint="Facial, uñas, pestañas", sw=["#fbf7f4", "#b97c74", "#2f2a28"],
         img="clinic", place="Av. Gabriel Miró, Calpe", ey="Salón de belleza · Calpe",
         h1="Tu rato para ti, en buenas manos",
         lead="Faciales, manicura, pestañas y depilación en un espacio tranquilo. Reserva online con tu profesional favorita en menos de un minuto.",
         days=[2, 3, 4, 5, 6], open=("10:00", "20:00"),
         cats=["Facial", "Uñas", "Pestañas y cejas", "Depilación"],
         tr=[("Higiene facial profunda", "Facial", 60, 55), ("Facial hidratante express", "Facial", 30, 32), ("Tratamiento antiedad", "Facial", 75, 85),
             ("Manicura semipermanente", "Uñas", 45, 25), ("Pedicura completa", "Uñas", 60, 35), ("Uñas de gel", "Uñas", 90, 45),
             ("Lifting de pestañas", "Pestañas y cejas", 50, 45), ("Diseño de cejas", "Pestañas y cejas", 20, 15),
             ("Depilación piernas completas", "Depilación", 40, 28), ("Depilación axilas e ingles", "Depilación", 25, 18)],
         staff=[("Laura", "Faciales y pestañas", "LA"), ("Nerea", "Uñas y nail art", "NE"), ("Sofía", "Depilación y faciales", "SO")],
         quiz=[("¿Qué te gustaría cuidar?", [("La piel de la cara", "Facial"), ("Manos y pies", "Uñas"), ("La mirada", "Pestañas y cejas"), ("Piel del cuerpo", "Depilación")]),
               ("¿Cuánto tiempo tienes?", [("Menos de 30 min", 25), ("Una hora", 55), ("Sin prisa", 90)]),
               ("¿Para qué es?", [("Cuidado habitual", "Ideal para mantener resultados cada 3–4 semanas."), ("Un evento especial", "Te recomendamos reservarlo 2–3 días antes del evento."), ("Darme un capricho", "Añade una bebida y 10 minutos de relax sin coste.")])],
         gift_t="Regala un rato de belleza", gift_note="Válido 12 meses en cualquier tratamiento."),
    dict(key="pelu", sub="Studio", label="Peluquería y barbería", hint="Corte, color y barba", sw=["#1c1b1a", "#c08552", "#efe8de"],
         img="cl_hair", place="Calle Mayor, Jávea", ey="Peluquería y barbería · Jávea",
         h1="Corte, color y barba con oficio",
         lead="Peluqueros y barberos con años de oficio, productos profesionales y una silla que siempre está a tu hora. Elige con quién y cuándo.",
         days=[2, 3, 4, 5, 6], open=("09:30", "20:00"),
         cats=["Corte", "Color", "Barbería", "Tratamientos"],
         tr=[("Corte de mujer y peinado", "Corte", 60, 38), ("Corte de hombre", "Corte", 30, 18), ("Corte infantil", "Corte", 20, 12),
             ("Color raíz", "Color", 75, 42), ("Mechas balayage", "Color", 150, 110), ("Matiz y brillo", "Color", 30, 22),
             ("Arreglo de barba", "Barbería", 20, 12), ("Afeitado clásico con toalla caliente", "Barbería", 40, 22), ("Corte + barba", "Barbería", 45, 26),
             ("Tratamiento de keratina", "Tratamientos", 120, 120), ("Hidratación profunda", "Tratamientos", 30, 20)],
         staff=[("Marco", "Barbero · afeitado clásico", "MA"), ("Elena", "Color y balayage", "EL"), ("Javi", "Cortes y peinados", "JA")],
         quiz=[("¿Qué buscas hoy?", [("Un buen corte", "Corte"), ("Cambiar el color", "Color"), ("Barba o afeitado", "Barbería"), ("Cuidar el pelo", "Tratamientos")]),
               ("¿Cuánto tiempo tienes?", [("Entro y salgo", 20), ("Una hora", 60), ("La tarde libre", 140)]),
               ("¿Cómo lo llevas ahora?", [("Mantener mi estilo", "Te recomendamos volver cada 4–6 semanas para mantenerlo."), ("Quiero un cambio", "Te haremos una consulta previa de 10 minutos sin coste."), ("No lo tengo claro", "Tu profesional te asesora antes de empezar.")])],
         gift_t="Regala un buen corte", gift_note="Válido 12 meses en cualquier servicio."),
    dict(key="fisio", sub="Fisio", label="Fisioterapia y masaje", hint="Lesiones, espalda, deporte", sw=["#f3f6f5", "#2f7a6f", "#20302d"],
         img="cl_physio", place="Centro, Benissa", ey="Fisioterapia y masaje · Benissa",
         h1="Vuelve a moverte sin dolor",
         lead="Fisioterapeutas colegiados, masaje terapéutico y pilates en grupos reducidos. Primera valoración completa para entender qué te pasa.",
         days=[1, 2, 3, 4, 5], open=("09:00", "21:00"),
         cats=["Fisioterapia", "Masaje", "Deportiva", "Pilates"],
         tr=[("Primera valoración y tratamiento", "Fisioterapia", 60, 50), ("Sesión de fisioterapia", "Fisioterapia", 45, 40), ("Punción seca", "Fisioterapia", 30, 35),
             ("Masaje relajante", "Masaje", 60, 50), ("Masaje descontracturante", "Masaje", 45, 45), ("Drenaje linfático", "Masaje", 60, 50),
             ("Readaptación de lesiones", "Deportiva", 60, 50), ("Masaje deportivo", "Deportiva", 30, 32),
             ("Pilates máquina (grupo 4)", "Pilates", 55, 22), ("Pilates individual", "Pilates", 55, 48)],
         staff=[("Pablo", "Fisioterapeuta colegiado · deportiva", "PA"), ("Irene", "Fisioterapeuta · suelo pélvico y pilates", "IR"), ("Clara", "Masajista terapéutica", "CL")],
         quiz=[("¿Qué te trae por aquí?", [("Dolor o lesión", "Fisioterapia"), ("Tensión y estrés", "Masaje"), ("Hago deporte", "Deportiva"), ("Quiero fortalecer", "Pilates")]),
               ("¿Cuánto tiempo tienes?", [("Media hora", 30), ("Unos 45 min", 45), ("Una hora", 60)]),
               ("¿Desde cuándo lo notas?", [("Es reciente", "Cuanto antes lo tratemos, antes se resuelve."), ("Hace meses", "Empezaremos con una valoración completa para ver el origen."), ("Es prevención", "Una sesión al mes ayuda a evitar recaídas.")])],
         gift_t="Regala bienestar", gift_note="Válido 12 meses en masajes y tratamientos."),
]

LOGOS = {
    "belleza": '<path d="M24 36c0-8 0-14 8-21-1 9-4 15-8 21zM24 36c0-6-1-11-7-15 0 7 3 12 7 15z"/>',
    "pelu": '<circle cx="17" cy="31" r="4"/><circle cx="31" cy="31" r="4"/><path d="M19.5 28 31 12M28.5 28 17 12"/>',
    "fisio": '<circle cx="24" cy="13" r="3"/><path d="M24 17v9M16 22h16M24 26l-6 10M24 26l6 10"/>',
}
WA_ICON = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" class="wa"><path d="M12.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.88 11.88 0 0 0 5.68 1.45c6.55 0 11.89-5.34 11.89-11.89S18.6 0 12.05 0zm5.42 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.08-.3-.15-1.26-.46-2.39-1.48-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.6.13-.14.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.03-.52-.07-.15-.67-1.61-.91-2.2-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48s1.06 2.88 1.21 3.07c.15.2 2.1 3.2 5.08 4.49 2.48 1.07 2.99.86 3.53.8.57-.06 1.76-.72 2.01-1.41.25-.7.25-1.29.17-1.41-.07-.13-.27-.2-.57-.35z"/></svg>'


def logo(k):
    return f'<svg viewBox="0 0 48 48" class="mk" aria-hidden="true"><circle cx="24" cy="24" r="22" fill="none" stroke="currentColor" stroke-width="1.2"/><g fill="none" stroke="var(--accent)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{LOGOS[k]}</g></svg>'


def concept(c, first):
    k = c["key"]
    h, hs = IMG[c["img"]]
    lz = "" if first else ' loading="lazy"'
    chips = '<button type="button" class="chip on" data-cat="">Todo</button>' + "".join(f'<button type="button" class="chip" data-cat="{e(x)}">{e(x)}</button>' for x in c["cats"])
    rows = "".join(f'<li class="tr" data-cat="{e(cat)}"><div><h4>{e(n)}</h4><p>{e(cat)} · {d} min</p></div><b>{p} €</b><button type="button" class="btn sm ol bk" data-i="{i}">Reservar</button></li>' for i, (n, cat, d, p) in enumerate(c["tr"]))
    staff = '<button type="button" class="pro on" data-s=""><span class="av">★</span><span><b>Cualquiera</b><small>La primera disponible</small></span></button>' + "".join(f'<button type="button" class="pro" data-s="{e(n)}"><span class="av">{ini}</span><span><b>{e(n)}</b><small>{e(r)}</small></span></button>' for n, r, ini in c["staff"])
    team = "".join(f'<div class="tm"><span class="av lg">{ini}</span><b>{e(n)}</b><small>{e(r)}</small></div>' for n, r, ini in c["staff"])
    trsel = "".join(f'<option value="{i}">{e(n)} · {d} min · {p} €</option>' for i, (n, cat, d, p) in enumerate(c["tr"]))
    quiz = "".join(f'<fieldset class="q" data-q="{qi}"{"" if qi == 0 else " hidden"}><legend><span>{qi + 1}/3</span>{e(qt)}</legend><div class="qo">{"".join(f"<button type=button data-v='{e(json.dumps(v, ensure_ascii=False))}'>{e(t)}</button>" for t, v in opts)}</div></fieldset>' for qi, (qt, opts) in enumerate(c["quiz"]))
    data = e(json.dumps({"tr": c["tr"], "days": c["days"], "open": c["open"], "staff": [s[0] for s in c["staff"]], "brand": "PureGrid " + c["sub"]}, ensure_ascii=False))
    return f"""<div class="cx" data-c="{k}" data-cfg="{data}"{"" if first else " hidden"}>
<header class="hd"><div class="w hdi"><a href="#" class="logo">{logo(k)}<span class="lt"><b>PureGrid</b><small>{e(c['sub'])}</small></span></a>
<nav class="nav"><a href="#{k}-precios">Precios</a><a href="#{k}-test">¿Qué me hago?</a><a href="#{k}-equipo">Equipo</a><a href="#{k}-regalo">Regalar</a></nav>
<a class="btn ac sm" href="#{k}-reserva">Reservar cita</a></div></header>
<section class="hero"><img src="{h}" srcset="{hs} 640w, {h} 1024w" sizes="100vw" alt="" width="1024" height="683"{lz}{' fetchpriority="high"' if first else ''}>
<div class="w hc"><p class="ey">{e(c['ey'])}</p><h1 class="d">{e(c['h1'])}</h1><p class="lead">{e(c['lead'])}</p>
<div class="hb"><a class="btn ac" href="#{k}-reserva">Reservar cita</a><a class="btn gh" href="#{k}-test">Ayúdame a elegir</a></div></div></section>

<section class="sec" id="{k}-precios"><div class="w">
<div class="sh"><div><p class="ey">Servicios y precios</p><h2 class="d">Precios claros, sin sorpresas</h2></div><div class="chips">{chips}</div></div>
<ul class="trs">{rows}</ul></div></section>

<section class="sec quiz" id="{k}-test"><div class="w qi">
<div><p class="ey">¿No sabes qué elegir?</p><h2 class="d">Tres preguntas y te lo decimos</h2><p class="sub">Un pequeño test para encontrar el servicio que mejor encaja contigo. Sin compromiso.</p></div>
<div class="qbox">{quiz}<div class="res" hidden><p class="ey">Te recomendamos</p><h3 class="rn"></h3><p class="rm"></p><p class="rt"></p><div class="rb"><button type="button" class="btn ac rbk">Reservar esto</button><button type="button" class="lnk redo">Repetir test</button></div></div></div>
</div></section>

<section class="sec bkg" id="{k}-reserva"><div class="w bi">
<div><p class="ey">Reserva online</p><h2 class="d">Elige servicio, profesional y hora</h2><p class="sub">Recibirás la confirmación al momento y un recordatorio por WhatsApp el día anterior.</p>
<ol class="steps"><li class="on">Servicio</li><li>Profesional</li><li>Día y hora</li><li>Tus datos</li></ol></div>
<form class="book" novalidate>
<label><span>Servicio</span><select name="t">{trsel}</select></label>
<div><span class="lbl">Profesional</span><div class="pros">{staff}</div></div>
<div><span class="lbl">Día</span><div class="days"></div></div>
<div><span class="lbl">Hora</span><div class="slots"></div><p class="hint muted">Las horas tachadas ya están reservadas.</p></div>
<div class="r2"><label><span>Nombre</span><input name="nm" required autocomplete="name"></label><label><span>Teléfono</span><input name="tel" required type="tel" autocomplete="tel"></label></div>
<button class="btn ac" type="submit">Confirmar cita</button>
<div class="ok" hidden><p class="ck">✓</p><p class="okt"></p><p class="muted"><b>Esto es una web de ejemplo:</b> en tu web real la cita entraría directamente en tu agenda.</p><button type="button" class="lnk again">Reservar otra cita</button></div>
</form></div></section>

<section class="sec" id="{k}-equipo"><div class="w"><p class="ey">El equipo</p><h2 class="d">Con quién vas a estar</h2><div class="team">{team}</div></div></section>

<section class="sec gift" id="{k}-regalo"><div class="w gi">
<div><p class="ey">Tarjeta regalo</p><h2 class="d">{e(c['gift_t'])}</h2><p class="sub">Elige el importe y escribe tu mensaje. La recibes al momento para enviarla por WhatsApp o imprimirla.</p>
<form class="gf" novalidate><div><span class="lbl">Importe</span><div class="amts"><button type="button" data-a="30">30 €</button><button type="button" data-a="50" class="on">50 €</button><button type="button" data-a="80">80 €</button><button type="button" data-a="120">120 €</button></div></div>
<div class="r2"><label><span>Para</span><input name="to" placeholder="Nombre" maxlength="24"></label><label><span>De parte de</span><input name="from" placeholder="Tu nombre" maxlength="24"></label></div>
<label><span>Mensaje</span><input name="msg" maxlength="70" placeholder="¡Feliz cumpleaños!"></label>
<button class="btn ac" type="submit">Comprar tarjeta regalo</button><p class="ok-msg" hidden><b>Esto es una web de ejemplo:</b> en tu web real el cliente pagaría con tarjeta o Bizum y recibiría la tarjeta en PDF.</p></form></div>
<div class="vc"><div class="vci"><div class="vh"><span class="lt"><b>PureGrid</b><small>{e(c['sub'])}</small></span><span class="code">PG-0000</span></div>
<p class="va">50 €</p><p class="vt">Para <b class="vto">…</b></p><p class="vm">“¡Feliz cumpleaños!”</p><p class="vf">De parte de <span class="vfr">…</span></p><p class="vn">{e(c['gift_note'])}</p></div></div>
</div></section>

<section class="sec info"><div class="w ii"><div><p class="ey">Dónde estamos</p><h2 class="d">{e(c['place'])}</h2></div><p class="muted hrs"></p></div></section>
<footer class="ft"><div class="w"><a href="#" class="logo">{logo(k)}<span class="lt"><b>PureGrid</b><small>{e(c['sub'])}</small></span></a>
<p>© PureGrid {e(c['sub'])} — negocio ficticio. Web de ejemplo diseñada por <a href="/">PureGrid</a> · <a href="/#ejemplos">Ver más ejemplos</a></p></div></footer>
</div>"""


CSS = r"""
@font-face{font-family:Manrope;src:url(/ejemplos/fonts/manrope-latin-400-normal.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:Manrope;src:url(/ejemplos/fonts/manrope-latin-600-normal.woff2) format("woff2");font-weight:600 700;font-display:swap}
@font-face{font-family:Manrope;src:url(/ejemplos/fonts/manrope-latin-800-normal.woff2) format("woff2");font-weight:800;font-display:swap}
@font-face{font-family:"Cormorant Garamond";src:url(/ejemplos/fonts/cormorant-garamond-latin-500-normal.woff2) format("woff2");font-weight:500;font-display:swap}
@font-face{font-family:"Cormorant Garamond";src:url(/ejemplos/fonts/cormorant-garamond-latin-500-italic.woff2) format("woff2");font-style:italic;font-weight:500;font-display:swap}
@font-face{font-family:"DM Serif Display";src:url(/ejemplos/fonts/dm-serif-display-latin-400-normal.woff2) format("woff2");font-display:swap}
:root,[data-c=belleza]{--bg:#fbf7f4;--sf:#fff;--alt:#f3e9e4;--ink:#2f2a28;--mu:#7a6d68;--ln:#eadfd9;--accent:#b97c74;--a2:#a88a7c;--onac:#fff;--disp:"Cormorant Garamond",Georgia,serif;--dw:500;--r:22px;--rb:999px;--hs:clamp(2.6rem,6.4vw,4.8rem);--ov:linear-gradient(to top,rgba(47,42,40,.7),rgba(47,42,40,.05) 65%)}
[data-c=pelu]{--bg:#1c1b1a;--sf:#252321;--alt:#211f1d;--ink:#efe8de;--mu:#a8a097;--ln:#36322e;--accent:#c08552;--a2:#c08552;--onac:#1c1b1a;--disp:"DM Serif Display",Georgia,serif;--dw:400;--r:2px;--rb:2px;--hs:clamp(2.6rem,7vw,5.2rem);--ov:linear-gradient(to right,rgba(20,19,18,.92),rgba(20,19,18,.3));color-scheme:dark}
[data-c=fisio]{--bg:#f3f6f5;--sf:#fff;--alt:#e4eeeb;--ink:#20302d;--mu:#5f706c;--ln:#d9e3e0;--accent:#2f7a6f;--a2:#2f7a6f;--onac:#fff;--disp:Manrope,system-ui,sans-serif;--dw:800;--r:14px;--rb:10px;--hs:clamp(2.3rem,5.6vw,4.2rem);--ov:linear-gradient(to top,rgba(19,34,31,.75),rgba(19,34,31,.1) 65%)}
*{box-sizing:border-box;margin:0;padding:0}html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{font-family:Manrope,system-ui,sans-serif;background:var(--bg);color:var(--ink);line-height:1.6;-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%;height:auto}a{color:inherit;text-decoration:none}button,input,select{font:inherit;color:inherit}[hidden]{display:none!important}
.w{max-width:1160px;margin:0 auto;padding:0 22px}
.d{font-family:var(--disp);font-weight:var(--dw);line-height:1.05;letter-spacing:-.01em}[data-c=pelu] .d{text-transform:uppercase;letter-spacing:.01em}[data-c=fisio] .d{letter-spacing:-.035em}[data-c=belleza] h1.d em{font-style:italic}
.ey{font-size:.7rem;font-weight:700;letter-spacing:.22em;text-transform:uppercase;color:var(--a2)}
.muted{color:var(--mu);font-size:.86rem}.sub{color:var(--mu);margin-top:12px;max-width:520px}
.demo{background:#111;color:#eee7dc;font-size:.76rem;text-align:center;padding:7px 14px}.demo a{color:#e6cf9d;font-weight:700;text-decoration:underline}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;background:var(--ink);color:var(--bg);padding:14px 24px;font-size:.84rem;font-weight:700;border-radius:var(--rb);border:1px solid transparent;cursor:pointer;transition:transform .2s}
.btn:hover{transform:translateY(-1px)}.btn.ac{background:var(--accent);color:var(--onac)}.btn.gh{background:transparent;color:#fff;border-color:rgba(255,255,255,.7)}.btn.ol{background:transparent;color:var(--ink);border-color:var(--ln)}.btn.sm{padding:9px 14px;font-size:.76rem}
.lnk{background:none;border:0;text-decoration:underline;color:var(--mu);cursor:pointer;font-size:.84rem}
.hd{position:sticky;top:0;z-index:40;background:color-mix(in srgb,var(--bg) 92%,transparent);backdrop-filter:blur(12px);border-bottom:1px solid var(--ln)}
.hdi{display:flex;align-items:center;justify-content:space-between;gap:20px;height:70px}
.logo{display:flex;align-items:center;gap:10px}.mk{width:40px;height:40px;flex:none}
.lt{display:flex;flex-direction:column;line-height:1}.lt b{font-family:var(--disp);font-weight:var(--dw);font-size:1.12rem;letter-spacing:.14em;text-transform:uppercase}.lt small{font-size:.6rem;font-weight:700;letter-spacing:.32em;text-transform:uppercase;color:var(--accent);margin-top:4px}
.nav{display:flex;gap:24px;font-size:.86rem;font-weight:600}.nav a{color:var(--mu)}.nav a:hover{color:var(--ink)}
.hero{position:relative;min-height:min(80vh,700px);display:flex;align-items:flex-end;color:#fff;overflow:hidden}.hero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero:after{content:"";position:absolute;inset:0;background:var(--ov)}[data-c=pelu] .hero{align-items:center}
.hc{position:relative;z-index:1;padding:110px 22px 56px;width:100%}.hc .ey{color:#fff;opacity:.85}.hc h1{font-size:var(--hs);max-width:15ch;margin:14px 0 16px}.lead{max-width:540px;font-size:1.05rem;opacity:.9}.hb{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}
.sec{padding:80px 0}h2.d{font-size:clamp(1.9rem,4.2vw,2.9rem);margin-top:10px}
.sh{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;margin-bottom:26px;flex-wrap:wrap}
.chips{display:flex;flex-wrap:wrap;gap:8px}.chip{border:1px solid var(--ln);background:var(--sf);border-radius:999px;padding:7px 14px;font-size:.8rem;font-weight:600;cursor:pointer}.chip.on{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.trs{list-style:none;display:grid;grid-template-columns:1fr 1fr;column-gap:48px}
.tr{display:grid;grid-template-columns:1fr auto auto;gap:16px;align-items:center;padding:16px 0;border-bottom:1px solid var(--ln)}
.tr h4{font-family:var(--disp);font-weight:var(--dw);font-size:1.22rem;line-height:1.25}[data-c=pelu] .tr h4,[data-c=fisio] .tr h4{font-size:1.02rem}[data-c=pelu] .tr h4{text-transform:uppercase;letter-spacing:.02em}
.tr p{font-size:.82rem;color:var(--mu)}.tr b{color:var(--accent);white-space:nowrap}
.quiz{background:var(--alt)}.qi,.bi,.gi{display:grid;grid-template-columns:.9fr 1.1fr;gap:56px;align-items:start}
.qbox{background:var(--sf);border:1px solid var(--ln);border-radius:var(--r);padding:30px;min-height:260px}
.q{border:0}.q legend{font-family:var(--disp);font-weight:var(--dw);font-size:1.6rem;line-height:1.2;margin-bottom:18px}.q legend span{display:block;font:700 .7rem Manrope,sans-serif;letter-spacing:.2em;color:var(--a2);margin-bottom:6px}
.qo{display:grid;grid-template-columns:1fr 1fr;gap:10px}.qo button{border:1px solid var(--ln);background:var(--bg);border-radius:calc(var(--r)*.6);padding:16px;text-align:left;font-weight:600;cursor:pointer;transition:border-color .2s,background .2s}.qo button:hover{border-color:var(--accent);background:var(--sf)}
.res h3{font-family:var(--disp);font-weight:var(--dw);font-size:2rem;line-height:1.1;margin:8px 0}.rm{font-weight:700;color:var(--accent)}.rt{color:var(--mu);margin:10px 0 20px}.rb{display:flex;align-items:center;gap:16px}
.steps{list-style:none;counter-reset:s;margin-top:26px}.steps li{counter-increment:s;padding:10px 0 10px 44px;position:relative;color:var(--mu);font-weight:600;border-bottom:1px solid var(--ln)}
.steps li:before{content:counter(s);position:absolute;left:0;top:8px;width:28px;height:28px;border-radius:50%;border:1px solid var(--ln);display:grid;place-items:center;font-size:.78rem}.steps li.on{color:var(--ink)}.steps li.on:before{background:var(--accent);color:var(--onac);border-color:var(--accent)}
.book,.gf{background:var(--sf);border:1px solid var(--ln);border-radius:var(--r);padding:28px;display:grid;gap:18px}.gf{background:transparent;border:0;padding:0;margin-top:24px}
.book label,.gf label{display:flex;flex-direction:column;gap:6px}.book label>span,.gf label>span,.lbl{font-size:.66rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--mu)}
.book input,.book select,.gf input{border:1px solid var(--ln);background:var(--bg);border-radius:calc(var(--r)*.5);padding:11px 12px;outline:none;width:100%}
.r2{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.pros{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:8px}.pro{display:flex;align-items:center;gap:10px;border:1px solid var(--ln);background:var(--bg);border-radius:calc(var(--r)*.6);padding:10px;text-align:left;cursor:pointer}
.pro.on{border-color:var(--accent);box-shadow:inset 0 0 0 1px var(--accent)}.pro small{display:block;font-size:.72rem;color:var(--mu);line-height:1.3}
.av{width:36px;height:36px;border-radius:50%;background:var(--alt);color:var(--accent);display:grid;place-items:center;font-weight:800;font-size:.78rem;flex:none}.av.lg{width:84px;height:84px;font-size:1.3rem;margin-bottom:14px}
.days{display:flex;gap:8px;overflow-x:auto;margin-top:8px;padding-bottom:4px}.day{flex:0 0 64px;border:1px solid var(--ln);background:var(--bg);border-radius:calc(var(--r)*.6);padding:8px 4px;text-align:center;cursor:pointer;line-height:1.2}.day small{display:block;font-size:.68rem;color:var(--mu);text-transform:uppercase}.day b{font-size:1.1rem}.day.on{background:var(--accent);color:var(--onac);border-color:var(--accent)}.day.on small{color:inherit}
.slots{display:grid;grid-template-columns:repeat(auto-fill,minmax(68px,1fr));gap:6px;margin-top:8px}.slot{border:1px solid var(--ln);background:var(--bg);border-radius:8px;padding:7px 0;font-size:.84rem;font-weight:600;cursor:pointer}.slot:disabled{opacity:.35;text-decoration:line-through;cursor:not-allowed}.slot.on{background:var(--accent);color:var(--onac);border-color:var(--accent)}
.hint{font-size:.76rem;margin-top:6px}.err{outline:2px solid var(--accent)}
.ok{text-align:center}.ck{width:46px;height:46px;border-radius:50%;background:var(--accent);color:var(--onac);display:grid;place-items:center;margin:0 auto 10px;font-weight:800}.okt{font-family:var(--disp);font-size:1.3rem;margin-bottom:8px}
.ok-msg{background:var(--alt);padding:14px;border-radius:10px;font-size:.86rem}
.team{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:30px}.tm{background:var(--sf);border:1px solid var(--ln);border-radius:var(--r);padding:28px;display:flex;flex-direction:column;align-items:flex-start}.tm b{font-family:var(--disp);font-weight:var(--dw);font-size:1.5rem}.tm small{color:var(--mu)}
.gift{background:var(--alt)}.amts{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}.amts button{border:1px solid var(--ln);background:var(--sf);border-radius:var(--rb);padding:10px 18px;font-weight:700;cursor:pointer}.amts button.on{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.vc{perspective:1000px;align-self:center}.vci{background:var(--ink);color:var(--bg);border-radius:calc(var(--r) + 4px);padding:30px;aspect-ratio:1.6;display:flex;flex-direction:column;box-shadow:0 30px 60px -30px rgba(0,0,0,.5);transform:rotate(-2deg);position:relative;overflow:hidden}
.vci:after{content:"";position:absolute;right:-60px;top:-60px;width:220px;height:220px;border-radius:50%;border:1px solid var(--accent);opacity:.5}
[data-c=pelu] .vci{background:#efe8de;color:#1c1b1a}
.vh{display:flex;justify-content:space-between;align-items:flex-start}.vci .lt small{color:var(--accent)}.code{font-size:.72rem;letter-spacing:.14em;opacity:.7}
.va{font-family:var(--disp);font-size:3.6rem;line-height:1;margin-top:auto}.vt{margin-top:8px}.vm{font-family:var(--disp);font-style:italic;font-size:1.2rem;opacity:.9}.vf{font-size:.84rem;opacity:.75}.vn{font-size:.7rem;opacity:.55;margin-top:8px}
.ii{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap}.hrs{font-size:1rem}
.ft{border-top:1px solid var(--ln);padding:34px 0 100px;background:var(--alt)}.ft p{font-size:.8rem;color:var(--mu);margin-top:14px}.ft p a{text-decoration:underline}
.fab{position:fixed;right:16px;bottom:16px;z-index:50;background:#25d366;color:#fff;border-radius:999px;padding:13px 18px;font-weight:700;font-size:.84rem;box-shadow:0 8px 24px rgba(0,0,0,.2);display:flex;align-items:center;gap:8px}.fab .wa{width:18px;height:18px}
.tsw{position:fixed;left:16px;bottom:16px;z-index:60}
.tsw-btn{display:flex;align-items:center;gap:10px;background:#111;color:#f3efe8;border:1px solid #333;border-radius:999px;padding:12px 18px;font-weight:700;font-size:.82rem;cursor:pointer;box-shadow:0 10px 30px rgba(0,0,0,.3)}
.tsw-btn .dot{width:14px;height:14px;border-radius:50%;background:conic-gradient(#b97c74 0 33%,#c08552 0 66%,#2f7a6f 0)}
.tsw-p{position:absolute;left:0;bottom:56px;width:310px;background:#111;color:#f3efe8;border-radius:16px;padding:14px;box-shadow:0 20px 50px rgba(0,0,0,.45);display:grid;gap:6px;opacity:0;transform:translateY(8px);pointer-events:none;transition:opacity .2s,transform .2s}
.tsw.open .tsw-p,.tsw:hover .tsw-p{opacity:1;transform:none;pointer-events:auto}
.tsw-h{font-weight:700;font-size:.9rem;padding:4px 6px 8px}.tsw-h small{display:block;font-weight:400;opacity:.65;font-size:.76rem;margin-top:2px}
.tsw-p button{display:flex;align-items:center;gap:12px;background:transparent;border:1px solid transparent;border-radius:10px;padding:9px 10px;cursor:pointer;text-align:left;color:inherit}
.tsw-p button:hover{background:#1f1f22}.tsw-p button[aria-pressed=true]{border-color:#e6cf9d;background:#1f1f22}
.sw{display:flex;flex:none}.sw i{width:18px;height:18px;border-radius:50%;border:2px solid #111;margin-left:-6px}.sw i:first-child{margin-left:0}
.tn b{display:block;font-size:.86rem}.tn small{font-size:.74rem;opacity:.65}
@media (max-width:900px){.nav{display:none}.trs{grid-template-columns:1fr}.qi,.bi,.gi{grid-template-columns:1fr;gap:32px}.team{grid-template-columns:1fr}}
@media (max-width:600px){.sec{padding:56px 0}.r2,.qo,.pros{grid-template-columns:1fr}.tr{grid-template-columns:1fr auto}.tr .bk{grid-column:1/-1;justify-self:start}.hc{padding:90px 22px 44px}.va{font-size:2.8rem}.vci{padding:22px}
.tsw-btn{padding:11px 14px;font-size:.76rem}.fab span{display:none}.fab{padding:13px}.tsw-p{width:min(310px,calc(100vw - 32px))}}
@media (prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
"""

JS = r"""
(function(){
var root=document.documentElement,KEY='pg-cl-tipo',blocks=[].slice.call(document.querySelectorAll('.cx'));
function show(k){if(!blocks.some(function(b){return b.dataset.c===k}))k=blocks[0].dataset.c;blocks.forEach(function(b){b.hidden=b.dataset.c!==k});root.dataset.c=k;try{localStorage.setItem(KEY,k)}catch(_){}
document.querySelectorAll('.tsw-p button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.k===k?'true':'false')})}
var start=null;try{start=new URLSearchParams(location.search).get('tipo')||localStorage.getItem(KEY)}catch(_){}show(start||blocks[0].dataset.c);
var sw=document.getElementById('tsw'),btn=sw.querySelector('.tsw-btn');
btn.addEventListener('click',function(){var o=sw.classList.toggle('open');btn.setAttribute('aria-expanded',o)});
sw.querySelectorAll('.tsw-p button').forEach(function(b){b.addEventListener('click',function(){show(b.dataset.k);window.scrollTo({top:0})})});
document.addEventListener('click',function(ev){if(!sw.contains(ev.target)){sw.classList.remove('open');btn.setAttribute('aria-expanded','false')}});
var DN=['dom','lun','mar','mié','jue','vie','sáb'],DL=['domingo','lunes','martes','miércoles','jueves','viernes','sábado'];
function mins(t){var p=t.split(':');return +p[0]*60+ +p[1]}function fmt(v){return String(Math.floor(v/60)).padStart(2,'0')+':'+String(v%60).padStart(2,'0')}
function hash(s){var h=0;for(var i=0;i<s.length;i++)h=(h*31+s.charCodeAt(i))|0;return Math.abs(h)}
blocks.forEach(function(cx){
 var cfg=JSON.parse(cx.dataset.cfg),TR=cfg.tr;
 cx.querySelector('.hrs').textContent=cfg.days.map(function(d){return DN[d]}).join(' · ')+' · '+cfg.open[0]+'–'+cfg.open[1];
 // price filter
 cx.querySelectorAll('.chip').forEach(function(c){c.addEventListener('click',function(){cx.querySelectorAll('.chip').forEach(function(x){x.classList.toggle('on',x===c)});cx.querySelectorAll('.tr').forEach(function(r){r.hidden=c.dataset.cat&&r.dataset.cat!==c.dataset.cat})})});
 // booking
 var f=cx.querySelector('.book'),sel=f.querySelector('[name=t]'),pro='',day=null,slot=null,steps=cx.querySelectorAll('.steps li');
 function step(n){steps.forEach(function(s,i){s.classList.toggle('on',i<=n)})}
 function goBook(i){sel.value=i;renderSlots();step(1);cx.querySelector('[id$=-reserva]').scrollIntoView({behavior:'smooth'})}
 cx.querySelectorAll('.tr .bk').forEach(function(b){b.addEventListener('click',function(){goBook(b.dataset.i)})});
 cx.querySelectorAll('.pro').forEach(function(p){p.addEventListener('click',function(){pro=p.dataset.s;cx.querySelectorAll('.pro').forEach(function(x){x.classList.toggle('on',x===p)});step(1);renderSlots()})});
 var dwrap=f.querySelector('.days'),t=new Date(),list=[];for(var i=0;list.length<10&&i<21;i++){var d=new Date(t);d.setDate(t.getDate()+i);if(cfg.days.indexOf(d.getDay())>-1)list.push(d)}
 list.forEach(function(d,i){var b=document.createElement('button');b.type='button';b.className='day'+(i===0?' on':'');b.innerHTML='<small>'+DN[d.getDay()]+'</small><b>'+d.getDate()+'</b>';b._d=d;
  b.addEventListener('click',function(){day=d;dwrap.querySelectorAll('.day').forEach(function(x){x.classList.toggle('on',x===b)});step(2);renderSlots()});dwrap.appendChild(b)});day=list[0];
 function renderSlots(){var sw=f.querySelector('.slots'),dur=TR[sel.value][2],o=mins(cfg.open[0]),c=mins(cfg.open[1]),now=new Date();sw.innerHTML='';slot=null;
  var today=day.toDateString()===now.toDateString(),nm=now.getHours()*60+now.getMinutes();
  for(var m=o;m+dur<=c;m+=30){var b=document.createElement('button');b.type='button';b.className='slot';b.textContent=fmt(m);
   var taken=hash(day.toDateString()+m+pro+sel.value)%10<3||(today&&m<nm+30);b.disabled=taken;
   (function(m,b){b.addEventListener('click',function(){slot=fmt(m);sw.querySelectorAll('.slot').forEach(function(x){x.classList.toggle('on',x===b)});step(3)})})(m,b);sw.appendChild(b)}}
 sel.addEventListener('change',function(){step(0);renderSlots()});renderSlots();
 f.addEventListener('submit',function(ev){ev.preventDefault();var good=true;['nm','tel'].forEach(function(n){var i=f.querySelector('[name='+n+']'),bad=!i.value.trim();i.classList.toggle('err',bad);if(bad)good=false});
  f.querySelector('.slots').classList.toggle('err',!slot);if(!slot)good=false;if(!good)return;
  var who=pro||cfg.staff[hash(slot+day)%cfg.staff.length];
  var ok=f.querySelector('.ok');ok.querySelector('.okt').textContent=TR[sel.value][0]+' con '+who+' · '+DL[day.getDay()]+' '+day.getDate()+' a las '+slot;
  [].forEach.call(f.children,function(ch){ch.hidden=ch!==ok});ok.hidden=false;steps.forEach(function(s){s.classList.add('on')})});
 f.querySelector('.again').addEventListener('click',function(){[].forEach.call(f.children,function(ch){ch.hidden=ch.classList.contains('ok')});step(0);renderSlots()});
 // quiz
 var ans=[],qs=cx.querySelectorAll('.q'),res=cx.querySelector('.res'),pick=0;
 qs.forEach(function(q,qi){q.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){ans[qi]=JSON.parse(b.dataset.v);q.hidden=true;
  if(qi<qs.length-1){qs[qi+1].hidden=false;return}
  var best=null;TR.forEach(function(t,i){if(t[1]!==ans[0])return;var s=Math.abs(t[2]-ans[1]);if(best===null||s<best.s)best={i:i,s:s}});pick=best.i;var t=TR[pick];
  res.querySelector('.rn').textContent=t[0];res.querySelector('.rm').textContent=t[2]+' min · '+t[3]+' €';res.querySelector('.rt').textContent=ans[2];res.hidden=false})})});
 res.querySelector('.rbk').addEventListener('click',function(){goBook(pick)});
 res.querySelector('.redo').addEventListener('click',function(){ans=[];res.hidden=true;qs.forEach(function(q,i){q.hidden=i>0})});
 // gift
 var g=cx.querySelector('.gf'),amt=50;function code(){return 'PG-'+(1000+hash((g.to.value||'')+(g.from.value||'')+amt)%9000)}
 function upd(){cx.querySelector('.va').textContent=amt+' €';cx.querySelector('.vto').textContent=g.to.value||'…';cx.querySelector('.vfr').textContent=g.from.value||'…';cx.querySelector('.vm').textContent='“'+(g.msg.value||'¡Feliz cumpleaños!')+'”';cx.querySelector('.code').textContent=code()}
 g.to=g.querySelector('[name=to]');g.from=g.querySelector('[name=from]');g.msg=g.querySelector('[name=msg]');
 g.querySelectorAll('.amts button').forEach(function(b){b.addEventListener('click',function(){amt=+b.dataset.a;g.querySelectorAll('.amts button').forEach(function(x){x.classList.toggle('on',x===b)});upd()})});
 [g.to,g.from,g.msg].forEach(function(i){i.addEventListener('input',upd)});upd();
 g.addEventListener('submit',function(ev){ev.preventDefault();g.querySelector('.ok-msg').hidden=false});
});
})();
"""


def page():
    blocks = "".join(concept(c, i == 0) for i, c in enumerate(C))
    opts = "".join(f'<button type="button" data-k="{c["key"]}" aria-pressed="false"><span class="sw">{"".join(f"<i style=background:{x}></i>" for x in c["sw"])}</span><span class="tn"><b>{e(c["label"])}</b><small>{e(c["hint"])}</small></span></button>' for c in C)
    ld = {"@context": "https://schema.org", "@type": "BeautySalon", "name": "PureGrid Beauty (ejemplo)", "address": {"@type": "PostalAddress", "addressLocality": "Calpe", "addressRegion": "Alicante", "addressCountry": "ES"}}
    return f"""<!doctype html>
<html lang="es" data-c="belleza">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Ejemplo de web para salón de belleza, peluquería o fisioterapia: reservas online | PureGrid</title>
<meta name="description" content="Ejemplo de web para salones de belleza, peluquerías, barberías y fisioterapia en la Costa Blanca: reserva online con profesional, precios con duración, test de servicios y tarjetas regalo.">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<script>try{{var c=new URLSearchParams(location.search).get('tipo')||localStorage.getItem('pg-cl-tipo');if(c)document.documentElement.dataset.c=c}}catch(_){{}}</script>
<link rel="preload" as="font" type="font/woff2" href="/ejemplos/fonts/manrope-latin-400-normal.woff2" crossorigin>
<link rel="stylesheet" href="{BASE}/cl.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head><body>
<div class="demo">Web de ejemplo creada por <a href="/">PureGrid</a> · Negocios ficticios · <a href="{e(DEMO_WA)}" target="_blank" rel="noopener">Quiero una web así</a></div>
{blocks}
<div class="tsw" id="tsw"><button type="button" class="tsw-btn" aria-expanded="false" aria-controls="tsw-p"><span class="dot"></span>Cambiar negocio</button>
<div class="tsw-p" id="tsw-p" role="dialog" aria-label="Tipos de negocio"><p class="tsw-h">Tres negocios, una base<small>Cambia de tipo y mira cómo cambian el estilo, los servicios, el equipo y las reservas.</small></p>{opts}</div></div>
<a class="fab" href="{e(DEMO_WA)}" target="_blank" rel="noopener">{WA_ICON}<span>Quiero una web así</span></a>
<script src="{BASE}/cl.js" defer></script>
</body></html>"""


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "cl.css").write_text(" ".join(CSS.split()), encoding="utf-8")
    (OUT / "cl.js").write_text(JS.strip(), encoding="utf-8")
    (OUT / "index.html").write_text(page(), encoding="utf-8")
    print("clinic built")


if __name__ == "__main__":
    main()
