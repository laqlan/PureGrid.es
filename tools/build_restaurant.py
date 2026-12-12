"""PureGrid Restaurante example: one site, four restaurant concepts switchable live.

Output: public/ejemplos/restaurante/index.html (+ rs.css, rs.js)
Run:    python3 tools/build_restaurant.py
"""
import html, json, pathlib, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "public" / "ejemplos" / "restaurante"
BASE = "/ejemplos/restaurante"
e = lambda s: html.escape(str(s), quote=True)
DEMO_WA = "https://wa.me/34625086391?text=" + urllib.parse.quote("Hola Lachlan, he visto el ejemplo de restaurante de PureGrid y quiero una web así.")

ALLERGENS = {"g": ("Gluten", "Gluten"), "l": ("Lácteos", "Dairy"), "h": ("Huevo", "Egg"), "p": ("Pescado", "Fish"),
             "c": ("Crustáceos", "Shellfish"), "m": ("Moluscos", "Molluscs"), "f": ("Frutos secos", "Nuts"), "s": ("Sulfitos", "Sulphites")}


def D(es, en, des, den, price, al="", veg=False):
    return dict(es=es, en=en, des=des, den=den, price=price, al=al, veg=veg)


C = [
    dict(
        key="marinero", sub="Arrocería", label="Arrocería frente al mar", hint="Familiar, arroces y pescado",
        sw=["#faf7f2", "#14283a", "#c0552f"], img="restaurant", img2="terrace",
        place="Paseo marítimo, Moraira", phone="965 00 00 01",
        ey="Arrocería · Frente al mar · Moraira",
        h1="Arroces, pescado de lonja y el mar delante",
        lead="Cocina de la Marina Alta desde 1987. Arroces al punto, gamba roja de Dénia y una terraza para alargar la sobremesa.",
        story_t="Tres generaciones junto al mismo puerto",
        story="Empezó como un chiringuito de redes y sombrillas. Hoy seguimos comprando el pescado cada mañana en la lonja, cocinando los arroces en paella de hierro y sirviendo la misma all i pebre que hacía la abuela Pepa.",
        facts=[("Lonja", "Pescado comprado cada mañana"), ("Paella de hierro", "Arroces por encargo"), ("Terraza", "Vistas al mar")],
        menu=[("Para empezar", "Starters", [
            D("Ensalada de tomate de la huerta", "Local tomato salad", "AOVE de la Marina Alta y bonito en escabeche", "Local olive oil and pickled bonito", "12", "p"),
            D("Clóchinas al vapor", "Steamed mussels", "Con limón y pimienta (temporada)", "With lemon and pepper (in season)", "14", "m"),
            D("Calamar de playa a la plancha", "Grilled squid", "Con ajo, perejil y alioli", "With garlic, parsley and aioli", "16", "m,h"),
            D("Croquetas de bacalao", "Salt-cod croquettes", "Seis unidades, caseras", "Six, homemade", "9", "g,l,h,p")]),
            ("Arroces · mín. 2 personas", "Rice · min. 2 people", [
            D("Arroz a banda", "Arroz a banda", "Con fumet de roca y alioli", "Rock-fish stock and aioli", "18 /pp", "p,c,h"),
            D("Arroz negro", "Black rice", "Con sepia y su tinta", "Cuttlefish and its ink", "19 /pp", "m,p,h"),
            D("Paella de verduras de temporada", "Seasonal vegetable paella", "Alcachofa, judía y garrofón", "Artichoke, green beans and butter beans", "16 /pp", "", True),
            D("Arroz meloso de bogavante", "Creamy lobster rice", "Para dos personas", "For two people", "34 /pp", "c,p,s")]),
            ("Del mar", "From the sea", [
            D("Gamba roja de Dénia", "Dénia red prawns", "A la plancha, según mercado", "Grilled, market price", "SM", "c"),
            D("Pescado del día a la sal", "Catch of the day in salt crust", "Lubina, dorada o corvina", "Sea bass, bream or meagre", "26", "p"),
            D("All i pebre de rape", "Monkfish all i pebre", "Guiso de pimentón y ajo", "Paprika and garlic stew", "22", "p")]),
            ("Postres", "Desserts", [
            D("Coca de llanda con helado", "Traditional sponge with ice cream", "Receta de la casa", "House recipe", "7", "g,l,h"),
            D("Flan de naranja", "Orange flan", "Con naranjas de la comarca", "With local oranges", "6", "l,h")])],
        dia=dict(t="Menú del mediodía", sub="Lunes a viernes · mediodía", price="19 €", note="Incluye pan, bebida y postre o café",
                 parts=[("Primero a elegir", ["Ensalada de la huerta", "Sopa de pescado", "Esgarraet con bacalao"]),
                        ("Segundo a elegir", ["Arroz del día", "Pescado del día a la plancha", "Pollo de corral al ajillo"]),
                        ("Postre", ["Fruta de temporada o flan de naranja"])]),
        hours=[("Martes a domingo", "13:00 – 16:00"), ("Viernes y sábado", "20:00 – 23:00"), ("Lunes", "Cerrado")],
        closed=[1], slots=["13:00", "13:30", "14:00", "14:30", "15:00", "20:30", "21:00", "21:30"],
        events_t="Comuniones, aniversarios y comidas de empresa",
        events="Reservamos la terraza o el salón para grupos de hasta 60 personas, con menús cerrados desde 35 € por persona y arroces para compartir.",
        ev=["Terraza privada hasta 60 personas", "Menús de grupo desde 35 €", "Tarta y cava por encargo"],
    ),
    dict(
        key="tapas", sub="Tapas", label="Bar de tapas moderno", hint="Joven, vinos y para compartir",
        sw=["#141414", "#e2a93b", "#d4553b"], img="rs_tapas", img2="rs_tapas",
        place="Puerto de Jávea", phone="965 00 00 02",
        ey="Tapas · Vermut · Vinos · Jávea Puerto",
        h1="Barra, vermut y tapas hasta tarde",
        lead="Cocina de mercado para compartir, vinos por copas que cambian cada semana y una barra donde siempre cabe uno más.",
        story_t="Una barra con buena compañía",
        story="Abrimos para tener el bar al que nos gustaría ir: producto local, recetas de siempre con un giro, vinos pequeños de bodegas de la zona y música bien elegida. Sin manteles y sin prisas.",
        facts=[("20 vinos", "por copas, cambian cada semana"), ("Vermut", "de grifo los domingos"), ("Cocina", "abierta hasta las 23:30")],
        menu=[("Clásicos", "Classics", [
            D("Patatas bravas", "Patatas bravas", "Salsa brava de la casa y alioli", "House brava sauce and aioli", "6,50", "h", True),
            D("Croquetas de jamón", "Ham croquettes", "Cuatro unidades", "Four", "7", "g,l,h"),
            D("Pan con tomate", "Tomato bread", "Pan de masa madre y AOVE", "Sourdough and olive oil", "3,50", "g", True),
            D("Jamón ibérico de bellota", "Acorn-fed Iberian ham", "Cortado a cuchillo, media ración", "Hand-carved, half portion", "14", "")]),
            ("Del mercado", "From the market", [
            D("Gambas al ajillo", "Garlic prawns", "En cazuela de barro", "In a clay pot", "12", "c"),
            D("Tataki de atún rojo", "Bluefin tuna tataki", "Con ajoblanco y uva", "With ajoblanco and grapes", "15", "p,f,s"),
            D("Berenjena a la brasa", "Charred aubergine", "Miso, miel y sésamo", "Miso, honey and sesame", "8,50", "", True),
            D("Bikini de sobrasada y queso", "Sobrasada and cheese toastie", "Con miel de romero", "With rosemary honey", "7,50", "g,l")]),
            ("Dulce", "Sweet", [
            D("Torrija caramelizada", "Caramelised torrija", "Con helado de vainilla", "With vanilla ice cream", "6", "g,l,h"),
            D("Tarta de queso", "Cheesecake", "Cremosa, al horno", "Baked, creamy", "6", "l,h,g")])],
        dia=dict(t="Menú barra", sub="Martes a viernes · mediodía", price="16 €", note="Tres tapas a elegir, una copa de vino o caña y café",
                 parts=[("Elige tres", ["Bravas", "Croquetas de jamón", "Berenjena a la brasa", "Ensaladilla de la casa", "Tapa del día"]),
                        ("Para beber", ["Copa de vino, caña o refresco"]), ("Y para terminar", ["Café o postre del día"])]),
        hours=[("Martes a jueves", "12:30 – 00:00"), ("Viernes y sábado", "12:30 – 01:00"), ("Domingo", "12:00 – 17:00 · vermut"), ("Lunes", "Cerrado")],
        closed=[1], slots=["13:00", "14:00", "15:00", "19:30", "20:30", "21:30", "22:30"],
        events_t="Cumpleaños, afterworks y catas privadas",
        events="Reserva la barra o la zona del fondo para tu grupo. Organizamos catas guiadas de vino local y sesiones de vermut con tapas maridadas.",
        ev=["Zona privada hasta 30 personas", "Catas de vino de la Marina Alta", "Menús de picoteo desde 28 €"],
    ),
    dict(
        key="degustacion", sub="Degustación", label="Menú degustación", hint="Alta cocina, un solo menú",
        sw=["#f3f0ea", "#1b1b1b", "#8c6d4f"], img="rs_fine", img2="rs_fine",
        place="Casco antiguo, Dénia", phone="965 00 00 03",
        ey="Cocina de autor · Dénia",
        h1="La Marina Alta en siete pases",
        lead="Un único menú degustación que cambia con la temporada. Doce mesas, una cocina abierta y el producto de los pescadores y huertos que conocemos por su nombre.",
        story_t="Cocinar lo que tenemos cerca",
        story="Cada menú nace de una conversación con quien nos trae el producto: la lonja de Dénia, los huertos de la Vall de Pop, los aceites de la Vall de Gallinera. Técnica sin artificio y un servicio cercano.",
        facts=[("12 mesas", "cena de martes a sábado"), ("Un menú", "que cambia cada estación"), ("Maridaje", "con vinos valencianos")],
        menu=[("Menú de invierno · 7 pases", "Winter menu · 7 courses", [
            D("Aperitivos de la huerta", "Garden snacks", "Tres bocados de temporada", "Three seasonal bites", "", "g,l", True),
            D("Gamba roja, cítricos y hinojo", "Red prawn, citrus and fennel", "Cruda y su cabeza a la brasa", "Raw, with the head grilled", "", "c"),
            D("Alcachofa, yema y trufa", "Artichoke, yolk and truffle", "De la Vall de Pop", "From the Vall de Pop", "", "h", True),
            D("Arroz de galeras", "Mantis shrimp rice", "Seco, en paella fina", "Thin and crispy", "", "c,p"),
            D("Salmonete y pil pil de sus espinas", "Red mullet, bone pil pil", "Con aceite de la Vall de Gallinera", "With local olive oil", "", "p"),
            D("Pichón, remolacha y cacao", "Pigeon, beetroot and cocoa", "Madurado diez días", "Aged ten days", "", "s"),
            D("Naranja, almendra y aceite", "Orange, almond and olive oil", "Postre", "Dessert", "", "f,l,h")]),
            ("Bodega", "Wine", [
            D("Maridaje clásico", "Classic pairing", "Cinco copas de vinos valencianos", "Five Valencian wines", "45", "s"),
            D("Maridaje sin alcohol", "Alcohol-free pairing", "Zumos y fermentados de la casa", "House juices and ferments", "30", "")])],
        dia=dict(t="Menú degustación", sub="Martes a sábado · cena", price="95 €", note="Avísanos de alergias al reservar · Adaptamos el menú a dietas vegetarianas",
                 parts=[("Siete pases", ["Aperitivos, cinco platos y postre"]), ("Maridaje", ["Clásico 45 € · Sin alcohol 30 €"]),
                        ("Duración", ["Unas 2 h 30 min"])]),
        hours=[("Martes a sábado", "Cena · 20:00 – 23:30"), ("Sábado", "Comida · 13:30 – 16:00"), ("Domingo y lunes", "Cerrado")],
        closed=[0, 1], slots=["20:00", "20:30", "21:00", "21:30"],
        events_t="Mesa del chef y restaurante en exclusiva",
        events="Para celebraciones especiales reservamos la mesa del chef, junto a la cocina, o el restaurante completo con un menú diseñado para la ocasión.",
        ev=["Mesa del chef para 6 personas", "Restaurante en exclusiva hasta 30", "Menú a medida y maridaje"],
    ),
    dict(
        key="taberna", sub="Taberna", label="Taberna del casco antiguo", hint="Rústica, brasa y cocina casera",
        sw=["#f6efe3", "#7a3b1e", "#6b7a3a"], img="rs_taberna", img2="rs_taberna",
        place="Casco antiguo, Benissa", phone="965 00 00 04",
        ey="Taberna · Brasa de leña · Benissa",
        h1="Brasa de leña, cocina de casa y vino de la tierra",
        lead="Una taberna de piedra en el casco antiguo. Carnes y verduras a la brasa, guisos de cuchara y el menú del día que comen los del pueblo.",
        story_t="La casa de siempre, con el fuego encendido",
        story="La taberna ocupa una casa del siglo XVIII que fue almazara. Encendemos la brasa con leña de olivo y almendro cada mañana y cocinamos los platos de la comarca: olleta, borreta, embutido de la tierra y cordero a la brasa.",
        facts=[("Leña de olivo", "para la brasa"), ("Menú del día", "14,50 € de lunes a viernes"), ("Vinos", "de la Marina Alta y Alicante")],
        menu=[("Para picar", "To share", [
            D("Embutido de la tierra a la brasa", "Grilled local sausages", "Longaniza, blanco y morcilla", "Longaniza, white and blood sausage", "11", "g"),
            D("Coca de tomate y pimiento", "Tomato and pepper coca", "Hecha en casa", "Homemade", "6", "g", True),
            D("Queso fresco de cabra", "Fresh goat's cheese", "Con miel y nueces", "With honey and walnuts", "8", "l,f", True)]),
            ("De cuchara", "Stews", [
            D("Olleta de blat", "Olleta de blat", "Guiso de trigo y legumbres", "Wheat and bean stew", "10", "g"),
            D("Arroz al horno", "Oven-baked rice", "Con garbanzos y embutido", "With chickpeas and sausage", "13", "")]),
            ("A la brasa", "From the grill", [
            D("Chuletillas de cordero", "Lamb chops", "Con patatas y alioli", "With potatoes and aioli", "18", "h"),
            D("Entrecot de vaca madurada", "Aged beef entrecôte", "300 g, con pimientos", "300 g, with peppers", "24", ""),
            D("Verduras de temporada a la brasa", "Grilled seasonal vegetables", "Con romesco", "With romesco", "12", "f,g", True)]),
            ("Postres caseros", "Homemade desserts", [
            D("Pastissets de boniato", "Sweet potato pastries", "Receta de la abuela", "Grandma's recipe", "5", "g,f"),
            D("Arroz con leche", "Rice pudding", "Con canela y limón", "With cinnamon and lemon", "5", "l")])],
        dia=dict(t="Menú del día", sub="Lunes a viernes · mediodía", price="14,50 €", note="Incluye pan, vino de la casa o agua, y postre o café",
                 parts=[("Primero", ["Olleta de blat", "Ensalada de la casa", "Coca de verduras"]),
                        ("Segundo", ["Arroz al horno", "Chuletillas a la brasa", "Pescado del día"]), ("Postre", ["Casero del día o café"])]),
        hours=[("Martes a domingo", "12:30 – 16:30"), ("Jueves a sábado", "20:00 – 23:00"), ("Lunes", "Cerrado")],
        closed=[1], slots=["13:00", "13:30", "14:00", "14:30", "20:00", "20:30", "21:00", "21:30"],
        events_t="Comidas familiares y celebraciones de pueblo",
        events="El salón de la almazara acoge comidas de hasta 45 personas. Preparamos cordero entero a la brasa y menús de fiesta con productos de la comarca.",
        ev=["Salón de la almazara hasta 45", "Cordero entero a la brasa por encargo", "Menús de celebración desde 30 €"],
    ),
]

IMG = {"restaurant": ("/ejemplos/img/restaurant.webp", "/ejemplos/img/restaurant-sm.webp"),
       "terrace": ("/img/hero.webp", "/ejemplos/img/villas-sm.webp")}
for k in ("rs_tapas", "rs_fine", "rs_taberna"):
    IMG[k] = (f"/ejemplos/img/{k}.webp", f"/ejemplos/img/{k}-sm.webp")

LOGOS = {
    "marinero": '<path d="M12 30c4-2 8-2 12 0s8 2 12 0M12 35c4-2 8-2 12 0s8 2 12 0" /><path d="M24 10v16M24 11l9 13H24" /><path d="M23 14 16 24h7"/>',
    "tapas": '<path d="M14 18h20l-2 6a8 8 0 0 1-16 0z"/><path d="M24 30v7M18 37h12"/><circle cx="30" cy="13" r="2.4"/>',
    "degustacion": '<circle cx="24" cy="24" r="11"/><path d="M10 13v22M8 13v6a2 2 0 0 0 4 0v-6M38 13c-2 3-2 8 0 10v12"/>',
    "taberna": '<path d="M16 36c-3-8 0-15 8-22 8 7 11 14 8 22z"/><path d="M24 36c-2-4-1-8 0-11 1 3 2 7 0 11"/><path d="M12 38h24"/>',
}


def logo(k):
    return f'<svg viewBox="0 0 48 48" class="mk" aria-hidden="true"><circle cx="24" cy="24" r="22" fill="none" stroke="currentColor" stroke-width="1.2"/><g fill="none" stroke="var(--accent)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{LOGOS[k]}</g></svg>'


def t2(es, en):
    return f'<span class="l-es">{e(es)}</span><span class="l-en">{e(en)}</span>'


WA_ICON = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" class="wa"><path d="M12.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.88 11.88 0 0 0 5.68 1.45c6.55 0 11.89-5.34 11.89-11.89S18.6 0 12.05 0zm5.42 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.08-.3-.15-1.26-.46-2.39-1.48-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.6.13-.14.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.03-.52-.07-.15-.67-1.61-.91-2.2-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48s1.06 2.88 1.21 3.07c.15.2 2.1 3.2 5.08 4.49 2.48 1.07 2.99.86 3.53.8.57-.06 1.76-.72 2.01-1.41.25-.7.25-1.29.17-1.41-.07-.13-.27-.2-.57-.35z"/></svg>'


def concept(c, first):
    k = c["key"]
    lz = "" if first else ' loading="lazy"'
    h, hs = IMG[c["img"]]
    cats = "".join(f'<button type="button" class="tab{" on" if i == 0 else ""}" data-tab="{i}">{t2(es, en)}</button>' for i, (es, en, _) in enumerate(c["menu"]))
    panels = ""
    for i, (es, en, items) in enumerate(c["menu"]):
        rows = ""
        for d in items:
            al = "".join(f'<abbr class="al" title="{ALLERGENS[a][0]}">{ALLERGENS[a][0][:2]}</abbr>' for a in d["al"].split(",") if a)
            veg = '<span class="veg" title="Vegetariano">V</span>' if d["veg"] else ""
            price = f'<b>{e(d["price"])}{" €" if d["price"] and d["price"] != "SM" and "/pp" not in d["price"] else ""}</b>'.replace(" /pp", " €/pers.")
            rows += f'<li class="dish" data-al="{d["al"]}"><div><h4>{t2(d["es"], d["en"])} {veg}</h4><p>{t2(d["des"], d["den"])}</p><p class="als">{al}</p></div>{price}</li>'
        panels += f'<ul class="dishes" data-panel="{i}"{"" if i == 0 else " hidden"}>{rows}</ul>'
    chips = "".join(f'<button type="button" class="chip" data-al="{a}" aria-pressed="false">{t2(es, en)}</button>' for a, (es, en) in ALLERGENS.items())
    dia = c["dia"]
    dparts = "".join(f'<div><h4>{e(t)}</h4><ul>{"".join(f"<li>{e(x)}</li>" for x in xs)}</ul></div>' for t, xs in dia["parts"])
    hours = "".join(f"<li><span>{e(a)}</span><b>{e(b)}</b></li>" for a, b in c["hours"])
    facts = "".join(f"<div><b>{e(a)}</b><span>{e(b)}</span></div>" for a, b in c["facts"])
    slots = "".join(f'<button type="button" class="slot" data-t="{s}">{s}</button>' for s in c["slots"])
    evl = "".join(f"<li>{e(x)}</li>" for x in c["ev"])
    i2 = IMG[c["img2"]][1]
    return f"""<div class="cx" data-c="{k}"{"" if first else " hidden"}>
<header class="hd"><div class="w hdi">
<a href="#" class="logo">{logo(k)}<span class="lt"><b>PureGrid</b><small>{e(c['sub'])}</small></span></a>
<nav class="nav"><a href="#{k}-carta">Carta</a><a href="#{k}-dia">{e(dia['t'])}</a><a href="#{k}-eventos">Grupos</a><a href="#{k}-info">Horario</a></nav>
<a class="btn ac sm" href="#{k}-reservar">Reservar</a></div></header>
<section class="hero"><img src="{h}" srcset="{hs} 640w, {h} 1024w" sizes="100vw" alt="" width="1024" height="683"{lz}{' fetchpriority="high"' if first else ''}>
<div class="w hc"><p class="ey">{e(c['ey'])}</p><h1 class="d">{e(c['h1'])}</h1><p class="lead">{e(c['lead'])}</p>
<div class="hb"><a class="btn ac" href="#{k}-reservar">Reservar mesa</a><a class="btn gh" href="#{k}-carta">Ver la carta</a></div></div></section>
<div class="facts">{facts}</div>

<section class="sec" id="{k}-carta"><div class="w">
<div class="sh"><div><p class="ey">La carta</p><h2 class="d">{'El menú de esta temporada' if k == 'degustacion' else 'Nuestra carta'}</h2></div>
<div class="lang" role="group" aria-label="Idioma de la carta"><button type="button" data-lang="es" aria-pressed="true">ES</button><button type="button" data-lang="en" aria-pressed="false">EN</button></div></div>
<div class="tabs" role="tablist">{cats}</div>
<div class="alf"><span>{t2('Ocultar platos con:', 'Hide dishes with:')}</span>{chips}</div>
{panels}
<p class="note">{t2('Precios con IVA incluido. Consulta a nuestro equipo cualquier alergia o intolerancia.', 'Prices include VAT. Please tell our team about any allergy or intolerance.')}</p>
</div></section>

<section class="sec dia" id="{k}-dia"><div class="w di">
<div><p class="ey" data-today>Hoy</p><h2 class="d">{e(dia['t'])}</h2><p class="dsub">{e(dia['sub'])}</p><p class="dprice">{e(dia['price'])}</p><p class="dnote">{e(dia['note'])}</p>
<p class="upd">Actualizado desde el móvil en 1 minuto</p></div>
<div class="dcard">{dparts}</div></div></section>

<section class="sec story"><div class="w si"><img src="{i2}" alt="" loading="lazy" width="640" height="427">
<div><p class="ey">Nuestra historia</p><h2 class="d">{e(c['story_t'])}</h2><p>{e(c['story'])}</p></div></div></section>

<section class="sec bk" id="{k}-reservar"><div class="w bi">
<div><p class="ey">Reservas</p><h2 class="d">Reserva tu mesa</h2><p>Elige día, hora y número de personas. Te confirmamos al momento y te recordamos la reserva por WhatsApp el mismo día.</p>
<ul class="hours">{hours}</ul></div>
<form class="book" data-closed="{','.join(map(str, c['closed']))}" novalidate>
<div class="r2"><label><span>Día</span><input type="date" name="d" required></label>
<label><span>Personas</span><select name="n">{''.join(f'<option{" selected" if i == 2 else ""}>{i}</option>' for i in range(1, 11))}<option value="11+">Más de 10</option></select></label></div>
<div><span class="lbl">Hora</span><div class="slots">{slots}</div></div>
<p class="closed" hidden>Ese día estamos cerrados. Elige otro día.</p>
<div class="r2"><label><span>Nombre</span><input name="nm" required autocomplete="name"></label><label><span>Teléfono</span><input name="tel" required type="tel" autocomplete="tel"></label></div>
<label><span>Alergias u ocasión especial (opcional)</span><input name="x"></label>
<button class="btn ac" type="submit">Confirmar reserva</button>
<div class="conf" hidden><p class="ck">✓</p><p class="cmsg"></p><p class="muted"><b>Esto es una web de ejemplo:</b> en tu web real la reserva entraría en tu agenda y el cliente recibiría la confirmación.</p></div>
</form></div></section>

<section class="sec ev" id="{k}-eventos"><div class="w ei">
<div><p class="ey">Grupos y eventos</p><h2 class="d">{e(c['events_t'])}</h2><p>{e(c['events'])}</p><ul class="ticks">{evl}</ul></div>
<form class="evf" data-demo><div class="r2"><label><span>Tipo de evento</span><select><option>Cumpleaños</option><option>Comida de empresa</option><option>Boda o comunión</option><option>Otro</option></select></label>
<label><span>Personas</span><input type="number" min="8" inputmode="numeric" placeholder="20"></label></div>
<div class="r2"><label><span>Fecha aproximada</span><input type="date"></label><label><span>Teléfono o email</span><input required></label></div>
<button class="btn" type="submit">Pedir propuesta</button><p class="ok-msg" hidden>Gracias. <b>Esto es una web de ejemplo:</b> en tu web real esta solicitud te llegaría por email y WhatsApp.</p></form>
</div></section>

<section class="sec info" id="{k}-info"><div class="w ii">
<div><p class="ey">Dónde estamos</p><h2 class="d">{e(c['place'])}</h2><p class="muted">Tel. {e(c['phone'])} (ficticio)</p></div>
<ul class="hours">{hours}</ul>
<div class="map" aria-hidden="true"><svg viewBox="0 0 300 180"><path d="M0 120c40-10 70 8 110-6s70-40 110-30 60 20 80 10v86H0z" fill="var(--alt)"/><path d="M0 120c40-10 70 8 110-6s70-40 110-30 60 20 80 10" fill="none" stroke="var(--a2)" stroke-width="1.5"/><g fill="none" stroke="var(--ln)"><path d="M20 20 280 40M40 70l200-50M130 0v110M210 10v90"/></g><circle cx="168" cy="62" r="8" fill="var(--accent)"/><circle cx="168" cy="62" r="18" fill="var(--accent)" opacity=".15"/></svg></div>
</div></section>
<footer class="ft"><div class="w"><a href="#" class="logo">{logo(k)}<span class="lt"><b>PureGrid</b><small>{e(c['sub'])}</small></span></a>
<p>© PureGrid {e(c['sub'])} — restaurante ficticio. Web de ejemplo diseñada por <a href="/">PureGrid</a> · <a href="/#ejemplos">Ver más ejemplos</a></p></div></footer>
</div>"""


CSS = r"""
@font-face{font-family:Manrope;src:url(/ejemplos/fonts/manrope-latin-400-normal.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:Manrope;src:url(/ejemplos/fonts/manrope-latin-600-normal.woff2) format("woff2");font-weight:600 700;font-display:swap}
@font-face{font-family:"Playfair Display";src:url(/ejemplos/fonts/playfair-display-latin-500-normal.woff2) format("woff2");font-weight:500;font-display:swap}
@font-face{font-family:"Playfair Display";src:url(/ejemplos/fonts/playfair-display-latin-500-italic.woff2) format("woff2");font-style:italic;font-weight:500;font-display:swap}
@font-face{font-family:"DM Serif Display";src:url(/ejemplos/fonts/dm-serif-display-latin-400-normal.woff2) format("woff2");font-display:swap}
@font-face{font-family:"Cormorant Garamond";src:url(/ejemplos/fonts/cormorant-garamond-latin-500-normal.woff2) format("woff2");font-weight:500;font-display:swap}
@font-face{font-family:"Cormorant Garamond";src:url(/ejemplos/fonts/cormorant-garamond-latin-500-italic.woff2) format("woff2");font-style:italic;font-weight:500;font-display:swap}
@font-face{font-family:Fraunces;src:url(/ejemplos/fonts/fraunces-latin-500-normal.woff2) format("woff2");font-weight:500;font-display:swap}
:root,[data-c=marinero]{--bg:#faf7f2;--sf:#fff;--alt:#efe8dc;--ink:#14283a;--mu:#5c6873;--ln:#e3dccf;--accent:#c0552f;--a2:#2c5b7a;--onac:#fff;--dk:#14283a;--disp:"Playfair Display",Georgia,serif;--dw:500;--dst:normal;--r:6px;--rb:999px;--up:none;--hs:clamp(2.4rem,6vw,4.4rem)}
[data-c=tapas]{--bg:#141414;--sf:#1d1d1d;--alt:#1a1a1a;--ink:#f4efe6;--mu:#a6a097;--ln:#2e2e2e;--accent:#e2a93b;--a2:#e2664a;--onac:#141414;--dk:#0c0c0c;--disp:"DM Serif Display",Georgia,serif;--dw:400;--dst:normal;--r:0px;--rb:0px;--up:uppercase;--hs:clamp(2.6rem,7vw,5.2rem);color-scheme:dark}
[data-c=degustacion]{--bg:#f3f0ea;--sf:#faf8f4;--alt:#e9e4da;--ink:#1b1b1b;--mu:#6a655d;--ln:#d9d2c6;--accent:#1b1b1b;--a2:#8c6d4f;--onac:#f3f0ea;--dk:#1b1b1b;--disp:"Cormorant Garamond",Georgia,serif;--dw:500;--dst:italic;--r:0px;--rb:0px;--up:none;--hs:clamp(2.6rem,6.5vw,5rem)}
[data-c=taberna]{--bg:#f6efe3;--sf:#fbf6ec;--alt:#ece1cd;--ink:#2b2119;--mu:#6d5e50;--ln:#dccdb3;--accent:#7a3b1e;--a2:#6b7a3a;--onac:#f6efe3;--dk:#2b2119;--disp:Fraunces,Georgia,serif;--dw:500;--dst:normal;--r:12px;--rb:12px;--up:none;--hs:clamp(2.3rem,6vw,4.2rem)}
*{box-sizing:border-box;margin:0;padding:0}html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{font-family:Manrope,system-ui,sans-serif;background:var(--bg);color:var(--ink);line-height:1.6;-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%;height:auto}a{color:inherit;text-decoration:none}button,input,select{font:inherit;color:inherit}
[hidden]{display:none!important}
.w{max-width:1160px;margin:0 auto;padding:0 22px}
.d{font-family:var(--disp);font-weight:var(--dw);line-height:1.06;letter-spacing:-.01em}
[data-c=tapas] .d{text-transform:uppercase;letter-spacing:.01em}[data-c=degustacion] h1.d,[data-c=degustacion] h2.d{font-style:italic}
.ey{font-size:.7rem;font-weight:700;letter-spacing:.24em;text-transform:uppercase;color:var(--a2)}
.muted{color:var(--mu);font-size:.88rem}
.demo{background:#0b0b0b;color:#eee7dc;font-size:.76rem;text-align:center;padding:7px 14px}.demo a{color:#e6cf9d;font-weight:700;text-decoration:underline}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;background:var(--ink);color:var(--bg);padding:14px 24px;font-size:.82rem;font-weight:700;letter-spacing:.05em;border-radius:var(--rb);border:1px solid transparent;cursor:pointer;transition:transform .2s,opacity .2s}
.btn:hover{transform:translateY(-1px);opacity:.92}.btn.ac{background:var(--accent);color:var(--onac)}.btn.gh{background:transparent;color:#fff;border-color:rgba(255,255,255,.7)}.btn.sm{padding:10px 16px;font-size:.76rem}
.hd{position:sticky;top:0;z-index:40;background:color-mix(in srgb,var(--bg) 90%,transparent);backdrop-filter:blur(12px);border-bottom:1px solid var(--ln)}
.hdi{display:flex;align-items:center;justify-content:space-between;gap:20px;height:70px}
.logo{display:flex;align-items:center;gap:10px}.mk{width:40px;height:40px;flex:none}
.lt{display:flex;flex-direction:column;line-height:1}.lt b{font-family:var(--disp);font-weight:var(--dw);font-size:1.15rem;letter-spacing:.14em;text-transform:uppercase}.lt small{font-size:.6rem;font-weight:700;letter-spacing:.32em;text-transform:uppercase;color:var(--accent);margin-top:4px}
.nav{display:flex;gap:26px;font-size:.86rem;font-weight:600}.nav a{color:var(--mu)}.nav a:hover{color:var(--ink)}
.hero{position:relative;min-height:min(86vh,760px);display:flex;align-items:flex-end;color:#fff;overflow:hidden}
.hero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero:after{content:"";position:absolute;inset:0;background:linear-gradient(to top,rgba(0,0,0,.78),rgba(0,0,0,.2) 60%,rgba(0,0,0,.05))}
[data-c=tapas] .hero:after{background:linear-gradient(to right,rgba(0,0,0,.85),rgba(0,0,0,.25))}
[data-c=degustacion] .hero{align-items:center;text-align:center}[data-c=degustacion] .hero:after{background:rgba(10,10,10,.55)}[data-c=degustacion] .hc h1,[data-c=degustacion] .lead{margin-left:auto;margin-right:auto}[data-c=degustacion] .hb{justify-content:center}
.hc{position:relative;z-index:1;padding:110px 22px 60px;width:100%}.hc .ey{color:#fff;opacity:.85}
.hc h1{font-size:var(--hs);max-width:15ch;margin:14px 0 16px}.lead{max-width:560px;font-size:1.06rem;opacity:.9}
.hb{display:flex;flex-wrap:wrap;gap:12px;margin-top:28px}
.facts{display:grid;grid-template-columns:repeat(3,1fr);background:var(--alt);border-bottom:1px solid var(--ln)}
.facts div{padding:22px 14px;text-align:center;border-right:1px solid var(--ln)}.facts div:last-child{border:0}
.facts b{display:block;font-family:var(--disp);font-weight:var(--dw);font-size:1.25rem}.facts span{font-size:.8rem;color:var(--mu)}
.sec{padding:84px 0}h2.d{font-size:clamp(1.9rem,4.4vw,3rem);margin-top:10px}
.sh{display:flex;justify-content:space-between;align-items:flex-end;gap:20px;margin-bottom:24px}
.lang{display:flex;border:1px solid var(--ln);border-radius:var(--rb);overflow:hidden}.lang button{border:0;background:transparent;padding:8px 14px;font-weight:700;font-size:.78rem;cursor:pointer;color:var(--mu)}.lang button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
.l-en{display:none}html.en .l-en{display:inline}html.en .l-es{display:none}
.tabs{display:flex;gap:6px;overflow-x:auto;border-bottom:1px solid var(--ln);margin-bottom:18px;scrollbar-width:none}
.tab{border:0;background:none;padding:12px 16px;font-weight:700;font-size:.88rem;color:var(--mu);cursor:pointer;border-bottom:2px solid transparent;white-space:nowrap}.tab.on{color:var(--ink);border-color:var(--accent)}
.alf{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:24px;font-size:.8rem;color:var(--mu)}
.chip{border:1px solid var(--ln);background:var(--sf);border-radius:999px;padding:5px 12px;font-size:.78rem;cursor:pointer;color:var(--ink)}.chip[aria-pressed=true]{background:var(--accent);color:var(--onac);border-color:var(--accent);text-decoration:line-through}
.dishes{list-style:none;display:grid;grid-template-columns:1fr 1fr;column-gap:56px}
.dish{display:flex;justify-content:space-between;gap:18px;padding:18px 0;border-bottom:1px dashed var(--ln)}
.dish h4{font-family:var(--disp);font-weight:var(--dw);font-size:1.28rem;line-height:1.25}[data-c=tapas] .dish h4{font-size:1.12rem;text-transform:uppercase;letter-spacing:.02em}
.dish p{font-size:.88rem;color:var(--mu)}.dish b{white-space:nowrap;color:var(--accent);font-weight:700}
.als{margin-top:6px;display:flex;gap:4px}.al{font-size:.62rem;font-weight:700;text-transform:uppercase;border:1px solid var(--ln);border-radius:4px;padding:1px 5px;text-decoration:none;color:var(--mu)}
.veg{display:inline-grid;place-items:center;width:18px;height:18px;border-radius:50%;background:var(--a2);color:#fff;font:700 .6rem Manrope,sans-serif;vertical-align:middle}
.note{margin-top:22px;font-size:.8rem;color:var(--mu)}
.dia{background:var(--dk);color:#f4efe6}[data-c=tapas] .dia{background:var(--accent);color:#141414}[data-c=tapas] .dia .ey{color:#141414}
.dia .ey{color:color-mix(in srgb,var(--accent) 60%,#fff)}[data-c=degustacion] .dia .ey{color:#c9b39a}
.di{display:grid;grid-template-columns:.8fr 1.2fr;gap:56px;align-items:center}
.dsub{opacity:.75;margin-top:8px}.dprice{font-family:var(--disp);font-size:3.4rem;line-height:1;margin:18px 0 8px}.dnote{opacity:.8;font-size:.92rem}
.upd{margin-top:22px;font-size:.74rem;opacity:.55;letter-spacing:.06em}
.dcard{display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.14);border-radius:var(--r);overflow:hidden}
[data-c=tapas] .dcard{background:rgba(0,0,0,.2);border-color:rgba(0,0,0,.2)}
.dcard>div{background:var(--dk);padding:22px}[data-c=tapas] .dcard>div{background:var(--accent)}
.dcard h4{font-size:.7rem;letter-spacing:.18em;text-transform:uppercase;opacity:.7;margin-bottom:10px}.dcard ul{list-style:none}.dcard li{font-family:var(--disp);font-size:1.12rem;line-height:1.35;padding:4px 0}
.story .si{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center}.story img{border-radius:var(--r);aspect-ratio:4/3;object-fit:cover;width:100%}.story p{color:var(--mu);margin-top:14px;font-size:1.04rem}
[data-c=taberna] .story img{border-radius:999px 999px var(--r) var(--r);aspect-ratio:4/5}
.bk{background:var(--alt)}.bi,.ei{display:grid;grid-template-columns:.9fr 1.1fr;gap:56px;align-items:start}.bi>div>p,.ei>div>p{color:var(--mu);margin:14px 0}
.hours{list-style:none;border-top:1px solid var(--ln);margin-top:16px}.hours li{display:flex;justify-content:space-between;gap:16px;padding:11px 0;border-bottom:1px solid var(--ln);font-size:.92rem}.hours span{color:var(--mu)}
.book,.evf{background:var(--sf);border:1px solid var(--ln);border-radius:var(--r);padding:28px;display:grid;gap:16px}
.book label,.evf label{display:flex;flex-direction:column;gap:6px}.book label>span,.evf label>span,.lbl{font-size:.66rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--mu)}
.book input,.book select,.evf input,.evf select{border:1px solid var(--ln);background:var(--bg);border-radius:calc(var(--r)*.7);padding:11px 12px;outline:none;width:100%}
.book input:focus,.book select:focus,.evf input:focus,.evf select:focus{border-color:var(--accent)}
.r2{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.slots{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}.slot{border:1px solid var(--ln);background:var(--bg);border-radius:var(--rb);padding:8px 14px;font-weight:600;font-size:.86rem;cursor:pointer}.slot.on{background:var(--accent);color:var(--onac);border-color:var(--accent)}
.closed{color:var(--accent);font-weight:600;font-size:.88rem}.err{outline:2px solid var(--accent)!important}
.conf{text-align:center;padding:10px 0 0}.ck{width:46px;height:46px;border-radius:50%;background:var(--a2);color:#fff;display:grid;place-items:center;margin:0 auto 10px;font-weight:800}.cmsg{font-family:var(--disp);font-size:1.4rem;margin-bottom:8px}
.ok-msg{background:var(--alt);padding:14px;border-radius:calc(var(--r)*.7);font-size:.88rem}
.ticks{list-style:none}.ticks li{padding:6px 0 6px 26px;position:relative}.ticks li:before{content:"";position:absolute;left:2px;top:13px;width:12px;height:6px;border-left:2px solid var(--accent);border-bottom:2px solid var(--accent);transform:rotate(-45deg)}
.ii{display:grid;grid-template-columns:1fr 1fr 1fr;gap:40px;align-items:center}.map svg{width:100%;border:1px solid var(--ln);border-radius:var(--r);background:var(--sf)}
.ft{border-top:1px solid var(--ln);padding:34px 0 100px;background:var(--alt)}.ft p{font-size:.8rem;color:var(--mu);margin-top:14px}.ft p a{text-decoration:underline}
.fab{position:fixed;right:16px;bottom:16px;z-index:50;background:#25d366;color:#fff;border-radius:999px;padding:13px 18px;font-weight:700;font-size:.84rem;box-shadow:0 8px 24px rgba(0,0,0,.2);display:flex;align-items:center;gap:8px}.fab .wa{width:18px;height:18px}
.tsw{position:fixed;left:16px;bottom:16px;z-index:60}
.tsw-btn{display:flex;align-items:center;gap:10px;background:#0b0b0b;color:#f3efe8;border:1px solid #333;border-radius:999px;padding:12px 18px;font-weight:700;font-size:.82rem;cursor:pointer;box-shadow:0 10px 30px rgba(0,0,0,.3)}
.tsw-btn .dot{width:14px;height:14px;border-radius:50%;background:conic-gradient(#c0552f 0 25%,#e2a93b 0 50%,#8c6d4f 0 75%,#6b7a3a 0)}
.tsw-p{position:absolute;left:0;bottom:56px;width:310px;background:#0b0b0b;color:#f3efe8;border-radius:16px;padding:14px;box-shadow:0 20px 50px rgba(0,0,0,.45);display:grid;gap:6px;opacity:0;transform:translateY(8px);pointer-events:none;transition:opacity .2s,transform .2s}
.tsw.open .tsw-p,.tsw:hover .tsw-p{opacity:1;transform:none;pointer-events:auto}
.tsw-h{font-weight:700;font-size:.9rem;padding:4px 6px 8px}.tsw-h small{display:block;font-weight:400;opacity:.65;font-size:.76rem;margin-top:2px}
.tsw-p button{display:flex;align-items:center;gap:12px;background:transparent;border:1px solid transparent;border-radius:10px;padding:9px 10px;cursor:pointer;text-align:left;color:inherit}
.tsw-p button:hover{background:#1c1c1f}.tsw-p button[aria-pressed=true]{border-color:#e6cf9d;background:#1c1c1f}
.sw{display:flex;flex:none}.sw i{width:18px;height:18px;border-radius:50%;border:2px solid #0b0b0b;margin-left:-6px}.sw i:first-child{margin-left:0}
.tn b{display:block;font-size:.86rem}.tn small{font-size:.74rem;opacity:.65}
@media (max-width:900px){.nav{display:none}.dishes{grid-template-columns:1fr}.di,.bi,.ei,.ii,.story .si{grid-template-columns:1fr;gap:32px}.dcard{grid-template-columns:1fr}}
@media (max-width:600px){.sec{padding:60px 0}.facts b{font-size:1rem}.facts div{padding:16px 6px}.facts span{font-size:.72rem}.r2{grid-template-columns:1fr}.sh{flex-direction:column;align-items:flex-start}.hc{padding:90px 22px 44px}
.tsw-btn{padding:11px 14px;font-size:.76rem}.fab span{display:none}.fab{padding:13px}.tsw-p{width:min(310px,calc(100vw - 32px))}.dprice{font-size:2.8rem}}
@media (prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
"""

JS = r"""
(function(){
var root=document.documentElement,KEY='pg-rs-concepto',blocks=[].slice.call(document.querySelectorAll('.cx'));
function show(k){var ok=blocks.some(function(b){return b.dataset.c===k});if(!ok)k=blocks[0].dataset.c;
blocks.forEach(function(b){b.hidden=b.dataset.c!==k});root.dataset.c=k;try{localStorage.setItem(KEY,k)}catch(_){}
document.querySelectorAll('.tsw-p button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.k===k?'true':'false')})}
var start=null;try{start=new URLSearchParams(location.search).get('concepto')||localStorage.getItem(KEY)}catch(_){}
show(start||blocks[0].dataset.c);
var sw=document.getElementById('tsw'),btn=sw.querySelector('.tsw-btn');
btn.addEventListener('click',function(){var o=sw.classList.toggle('open');btn.setAttribute('aria-expanded',o)});
sw.querySelectorAll('.tsw-p button').forEach(function(b){b.addEventListener('click',function(){show(b.dataset.k);window.scrollTo({top:0})})});
document.addEventListener('click',function(ev){if(!sw.contains(ev.target)){sw.classList.remove('open');btn.setAttribute('aria-expanded','false')}});
// today label
var td=new Date(),lbl='Hoy, '+td.toLocaleDateString('es-ES',{weekday:'long',day:'numeric',month:'long'});
document.querySelectorAll('[data-today]').forEach(function(el){el.textContent=lbl});
blocks.forEach(function(cx){
 // tabs
 cx.querySelectorAll('.tab').forEach(function(t){t.addEventListener('click',function(){cx.querySelectorAll('.tab').forEach(function(x){x.classList.toggle('on',x===t)});cx.querySelectorAll('[data-panel]').forEach(function(p){p.hidden=p.dataset.panel!==t.dataset.tab})})});
 // allergen filter
 var off={};cx.querySelectorAll('.chip').forEach(function(c){c.addEventListener('click',function(){var a=c.dataset.al;off[a]=!off[a];c.setAttribute('aria-pressed',off[a]?'true':'false');
  cx.querySelectorAll('.dish').forEach(function(d){var al=d.dataset.al?d.dataset.al.split(','):[];d.hidden=al.some(function(x){return off[x]})})})});
 // language
 cx.querySelectorAll('[data-lang]').forEach(function(b){b.addEventListener('click',function(){root.classList.toggle('en',b.dataset.lang==='en');document.querySelectorAll('[data-lang]').forEach(function(x){x.setAttribute('aria-pressed',x.dataset.lang===b.dataset.lang?'true':'false')})})});
 // booking
 var f=cx.querySelector('.book');if(f){var d=f.querySelector('[name=d]'),closed=f.dataset.closed.split(',').map(Number),slot=null,iso=function(x){return new Date(x.getTime()-x.getTimezoneOffset()*6e4).toISOString().slice(0,10)};
  var t=new Date();d.min=iso(t);while(closed.indexOf(t.getDay())>-1)t.setDate(t.getDate()+1);d.value=iso(t);
  function chk(){var day=new Date(d.value+'T12:00').getDay(),c=closed.indexOf(day)>-1;f.querySelector('.closed').hidden=!c;return !c}
  d.addEventListener('change',chk);
  f.querySelectorAll('.slot').forEach(function(s){s.addEventListener('click',function(){slot=s.dataset.t;f.querySelectorAll('.slot').forEach(function(x){x.classList.toggle('on',x===s)})})});
  f.addEventListener('submit',function(ev){ev.preventDefault();var ok=chk();['nm','tel'].forEach(function(n){var i=f.querySelector('[name='+n+']');i.classList.toggle('err',!i.value.trim());if(!i.value.trim())ok=false});
   var sl=f.querySelector('.slots');sl.classList.toggle('err',!slot);if(!slot)ok=false;if(!ok)return;
   var dt=new Date(d.value+'T12:00').toLocaleDateString('es-ES',{weekday:'long',day:'numeric',month:'long'}),n=f.querySelector('[name=n]').value;
   f.querySelector('.cmsg').textContent='Mesa para '+n+' · '+dt+' · '+slot;[].forEach.call(f.children,function(ch){if(!ch.classList.contains('conf'))ch.hidden=true});f.querySelector('.conf').hidden=false})}
 cx.querySelectorAll('form[data-demo]').forEach(function(fm){fm.addEventListener('submit',function(ev){ev.preventDefault();fm.querySelector('.ok-msg').hidden=false})});
});
})();
"""


def page():
    blocks = "".join(concept(c, i == 0) for i, c in enumerate(C))
    opts = "".join(f'<button type="button" data-k="{c["key"]}" aria-pressed="false"><span class="sw">{"".join(f"<i style=background:{x}></i>" for x in c["sw"])}</span><span class="tn"><b>{e(c["label"])}</b><small>{e(c["hint"])}</small></span></button>' for c in C)
    ld = {"@context": "https://schema.org", "@type": "Restaurant", "name": "PureGrid Arrocería (ejemplo)", "servesCuisine": ["Mediterránea", "Arroces"], "acceptsReservations": True, "address": {"@type": "PostalAddress", "addressLocality": "Moraira", "addressRegion": "Alicante", "addressCountry": "ES"}}
    return f"""<!doctype html>
<html lang="es" data-c="marinero">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Ejemplo de web para restaurante: reservas, carta y menú del día | PureGrid</title>
<meta name="description" content="Ejemplo de web para restaurantes de la Costa Blanca: reservas online, carta con alérgenos en español e inglés, menú del día y eventos. Cuatro estilos de restaurante en una demo.">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<script>try{{var c=new URLSearchParams(location.search).get('concepto')||localStorage.getItem('pg-rs-concepto');if(c)document.documentElement.dataset.c=c}}catch(_){{}}</script>
<link rel="preload" as="font" type="font/woff2" href="/ejemplos/fonts/manrope-latin-400-normal.woff2" crossorigin>
<link rel="stylesheet" href="{BASE}/rs.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head><body>
<div class="demo">Web de ejemplo creada por <a href="/">PureGrid</a> · Restaurantes ficticios · <a href="{e(DEMO_WA)}" target="_blank" rel="noopener">Quiero una web así</a></div>
{blocks}
<div class="tsw" id="tsw"><button type="button" class="tsw-btn" aria-expanded="false" aria-controls="tsw-p"><span class="dot"></span>Cambiar restaurante</button>
<div class="tsw-p" id="tsw-p" role="dialog" aria-label="Tipos de restaurante"><p class="tsw-h">Cuatro restaurantes, una base<small>Cambia de concepto y mira cómo cambia todo: estilo, carta, menú y horarios.</small></p>{opts}</div></div>
<a class="fab" href="{e(DEMO_WA)}" target="_blank" rel="noopener">{WA_ICON}<span>Quiero una web así</span></a>
<script src="{BASE}/rs.js" defer></script>
</body></html>"""


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "rs.css").write_text(" ".join(CSS.split()), encoding="utf-8")
    (OUT / "rs.js").write_text(JS.strip(), encoding="utf-8")
    (OUT / "index.html").write_text(page(), encoding="utf-8")
    print("restaurant built")


if __name__ == "__main__":
    main()
