# -*- coding: utf-8 -*-
import os, sys, re, shutil
sys.path.insert(0, os.path.dirname(__file__))
from base import *
from base import PREVIEW, AUTORIA, FIRMA
from c_servicios import SERVICIOS, P
from c_zonas import ZONAS
from c_guias import GUIAS
from c_extra import SERV_EXTRA, ZONA_EXTRA
from c_extra2 import SERV_P2, ZONA_P2
for _k, _v in SERV_EXTRA.items():
    if _k in SERV_P2:
        _v = _v[:3] + (_v[3] + SERV_P2[_k][0],)
        SERVICIOS[_k]["faqs"].append(SERV_P2[_k][1])
    SERVICIOS[_k]["secciones"].append(_v)
for _k, _v in ZONA_EXTRA.items():
    ZONAS[_k]["consejo_resp"], ZONAS[_k]["consejo_body"] = _v[0], _v[1]
    ZONAS[_k]["faqs"].append(_v[2])
    ZONAS[_k]["consejo_body"] += ZONA_P2.get(_k, "")

OUT = sys.argv[1]
URLS = []  # (path, priority)


def emit(c, doc, prio="0.7", filename="index.html", sitemap=True):
    write(OUT, c, doc, filename)
    if sitemap:
        URLS.append((c.path, prio))


def tabla_precios(filas):
    rows = "".join(f"<tr><th scope=\"row\">{esc(a)}</th><td>{b}</td></tr>" for a, b in filas)
    return f'<table class="tabla"><thead><tr><th scope="col">Trabajo</th><th scope="col">Precio orientativo</th></tr></thead><tbody>{rows}</tbody></table>'


GUIA_DE_SERV = {g["servicio"]: s for s, g in GUIAS.items()}
GUIA_NOMBRE = {s: g["h1"] for s, g in GUIAS.items()}

# ====================== SERVICIOS ======================
for slug in SERV_ORDEN:
    s = SERVICIOS[slug]
    c = Ctx(f"servicios/{slug}/")
    nombre = s["nombre"]
    nl = nombre[0].lower() + nombre[1:]
    crumbs = [("Inicio", ""), ("Servicios", "servicios/"), (SERV_NOMBRE[slug], c.path)]
    body = []
    averias = "".join(f"<li>{a}</li>" for a in s["averias"])
    body.append(seccion("averias", f"Averías y trabajos de {nl} que resolvemos",
        f"Estos son los trabajos de {nl} que más nos piden en Madrid. La mayoría los resolvemos en la primera visita, porque el técnico sale con el material habitual en la furgoneta. Si hace falta una pieza concreta, te lo decimos y acordamos la vuelta lo antes posible.",
        f'<ul class="lista-check">{averias}</ul>'))
    pasos = "".join(f"<li><h3>{t}</h3><p>{d}</p></li>" for t, d in s["pasos"])
    body.append(seccion("como-trabajamos", "Precio antes de tocar nada",
        "Trabajamos siempre igual: escuchamos qué pasa, te decimos cuándo llegamos, revisamos y te damos el precio antes de tocar nada. Solo empezamos cuando tú das el visto bueno. Al terminar, probamos que todo funciona, limpiamos la zona y te entregamos factura del trabajo realizado.",
        f'<ol class="pasos">{pasos}</ol>'))
    for hid, h2, resp, cuerpo in s["secciones"]:
        body.append(seccion(hid, h2, resp, cuerpo))
    body.append(seccion("precios", f"Precios orientativos de {nl}", s["precio_resp"],
        tabla_precios(s["precios"]) + f'<p>Los precios incluyen [IVA INCLUIDO O NO: A CONFIRMAR]. Tienes todos los rangos y qué encarece una urgencia en la página de <a href="{c.L("precios/")}">precios orientativos</a>.</p>'))
    body.append(seccion("zonas", f"Dónde damos el servicio de {nl}",
        f"Damos el servicio de {nl} en todo Madrid, con base en Santa Eugenia (Villa de Vallecas). En el sureste llegamos en unos 30 minutos a las urgencias. Estas son las zonas donde más trabajamos; en cada una te contamos tiempos de llegada y las averías más típicas del barrio.",
        lista_zonas(c) + f'<p><a href="{c.L("zonas/")}">Ver mapa de cobertura</a>.</p>'))
    body.append(oculta(seccion("casos", "Casos reales",
        "Aquí mostramos trabajos reales de este servicio, con fotos del antes y el después y el barrio donde se hicieron. Solo publicamos casos de clientes que nos dan permiso. Si quieres ver más, en nuestra ficha de Google hay fotos y opiniones de clientes verificados.",
        '<div class="rejilla-2">' + foto(s["foto"][0] + " (antes)", s["foto"][1] + ", antes de la reparación") + foto(s["foto"][0] + " (después)", s["foto"][1] + ", después de la reparación") + '</div><p>[CASO REAL: barrio, avería, solución y tiempo empleado]</p>'), "Casos reales del servicio"))
    body.append(faqs_html(s["faqs"], f"Preguntas frecuentes sobre {nl}",
        f"Estas son las dudas que más nos plantean los clientes antes de pedir un servicio de {nl}. Si tu pregunta no está aquí, llámanos al {TEL1} o escríbenos por WhatsApp y te respondemos al momento, a cualquier hora del día."))
    rel = s["relacionados"]
    guia = GUIA_DE_SERV.get(slug)
    extra_guia = f'<p>Te puede servir esta guía: <a href="{c.L("guias/" + guia + "/")}">{GUIA_NOMBRE[guia]}</a>.</p>' if guia else ""
    body.append(seccion("relacionados", "Si la avería no viene sola",
        "Muchas averías no vienen solas: una fuga puede afectar a la instalación eléctrica y un aire acondicionado nuevo puede pedir una línea propia. Como hacemos fontanería, electricidad, calefacción y climatización, resolvemos todo en la misma visita y con un único interlocutor.",
        tarjetas_servicios(c, rel) + extra_guia))
    body.append(cta(c, s["wa"]))
    schema = [service_schema(nombre, c.path, re.sub("<[^>]+>", "", s["lead"])), faq_schema(s["faqs"])]
    doc = page(c, title=s["title"], desc=s["desc"], h1=s["h1"], crumbs=crumbs, wa=s["wa"],
               hero_lead=s["lead"], hero_extra=confianza() + botones(s["wa"]), body="\n".join(body), schema_extra=schema)
    emit(c, doc, "0.9")

# ====================== ZONAS ======================
def mapa_svg(destacada=None):
    lon0, lon1, lat0, lat1 = -3.78, -3.40, 40.28, 40.45
    W, H = 760, 440
    def xy(lat, lon):
        return round((lon - lon0) / (lon1 - lon0) * (W - 80) + 40), round((lat1 - lat) / (lat1 - lat0) * (H - 80) + 40)
    bx, by = xy(*GEO)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t">',
           f'<title id="t">Mapa esquemático de cobertura de Hartes Rohr{(" en " + ZONAS[destacada]["nombre"]) if destacada else ""} desde Santa Eugenia</title>',
           f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
           f'<circle cx="{bx}" cy="{by}" r="120" fill="#c84b24" fill-opacity=".07" stroke="#c84b24" stroke-opacity=".35" stroke-dasharray="6 6"/>',
           f'<circle cx="{bx}" cy="{by}" r="260" fill="none" stroke="#14181b" stroke-opacity=".25" stroke-dasharray="6 6"/>',
           f'<text x="{bx + 6}" y="{by - 124}" font-size="20" fill="#a93d1c" font-family="system-ui,sans-serif">~15 min</text>',
           f'<text x="{bx + 6}" y="{by - 264}" font-size="20" fill="#14181b" font-family="system-ui,sans-serif">~30 min</text>']
    # Madrid centro como referencia
    mx, my = xy(40.4168, -3.7038)
    out.append(f'<circle cx="{mx}" cy="{my}" r="5" fill="#4a5258"/><text x="{mx + 8}" y="{my + 4}" font-size="20" fill="#14181b" font-family="system-ui,sans-serif">Centro de Madrid (Sol)</text>')
    for z in ZONAS_ORDEN:
        lat, lon = ZONAS[z]["geo"]
        x, y = xy(lat, lon)
        on = (z == destacada)
        if on:
            out.append(f'<line x1="{bx}" y1="{by}" x2="{x}" y2="{y}" stroke="#c84b24" stroke-width="3" stroke-dasharray="8 5"/>')
        r = 9 if on else 6
        fill = "#c84b24" if on else "#14181b"
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/>')
        dy = -10 if z in ("valdebernardo", "vicalvaro", "coslada") else 18
        anchor = "end" if z in ("valdebernardo", "puente-de-vallecas") else "start"
        dx = -10 if anchor == "end" else 10
        if z == "santa-eugenia":
            continue
        out.append(f'<text x="{x + dx}" y="{y + dy}" font-size="{24 if on else 19}" font-weight="{700 if on else 400}" text-anchor="{anchor}" fill="#14181b" font-family="system-ui,sans-serif">{ZONAS[z]["nombre"]}</text>')
    out.append(f'<circle cx="{bx}" cy="{by}" r="11" fill="#c84b24" stroke="#fff" stroke-width="3"/><text x="{bx + 14}" y="{by + 26}" font-size="21" font-weight="700" fill="#a93d1c" font-family="system-ui,sans-serif">Base: Santa Eugenia</text>')
    out.append('</svg>')
    return "\n".join(out)


os.makedirs(os.path.join(OUT, "img"), exist_ok=True)
with open(os.path.join(OUT, "img", "mapa-cobertura.svg"), "w", encoding="utf-8") as f:
    f.write(mapa_svg())
for z in ZONAS_ORDEN:
    with open(os.path.join(OUT, "img", f"mapa-{z}.svg"), "w", encoding="utf-8") as f:
        f.write(mapa_svg(z))

VECINAS = {"santa-eugenia": ["villa-de-vallecas", "ensanche-de-vallecas", "valdebernardo", "vicalvaro"],
           "villa-de-vallecas": ["santa-eugenia", "ensanche-de-vallecas", "puente-de-vallecas"],
           "puente-de-vallecas": ["villa-de-vallecas", "moratalaz", "santa-eugenia"],
           "ensanche-de-vallecas": ["santa-eugenia", "villa-de-vallecas", "rivas-vaciamadrid"],
           "moratalaz": ["puente-de-vallecas", "vicalvaro", "valdebernardo"],
           "vicalvaro": ["valdebernardo", "santa-eugenia", "coslada", "moratalaz"],
           "valdebernardo": ["vicalvaro", "santa-eugenia", "moratalaz"],
           "rivas-vaciamadrid": ["arganda-del-rey", "santa-eugenia", "ensanche-de-vallecas"],
           "coslada": ["san-fernando-de-henares", "vicalvaro"],
           "san-fernando-de-henares": ["coslada", "vicalvaro"],
           "arganda-del-rey": ["rivas-vaciamadrid", "ensanche-de-vallecas"],
           "getafe": ["villa-de-vallecas", "ensanche-de-vallecas", "puente-de-vallecas"]}

for z in ZONAS_ORDEN:
    d = ZONAS[z]
    n = d["nombre"]
    c = Ctx(f"zonas/{z}/")
    wa = f"Hola, necesito un fontanero o electricista urgente en {n}"
    crumbs = [("Inicio", ""), ("Zonas", "zonas/"), (n, c.path)]
    serv_txt = {s: r for s, r in d["servicios"]}
    body = []
    body.append(seccion("servicios", f"Servicios disponibles en {n}",
        f"En {n} damos todos nuestros servicios: fontanería, desatascos, electricidad, calefacción, aire acondicionado y pequeñas reformas. Estos son los que más nos piden en la zona y el motivo. Las urgencias se atienden las 24 horas y el resto de trabajos, con cita a la hora que te venga bien.",
        tarjetas_servicios(c, [s for s, _ in d["servicios"]], serv_txt) + f'<p>También: ' + ", ".join(f'<a href="{c.L("servicios/" + s + "/")}">{SERV_NOMBRE[s].lower()}</a>' for s in SERV_ORDEN if s not in serv_txt) + '.</p>'))
    body.append(seccion("como-llegamos", f"Cómo llegamos a {n} desde Santa Eugenia",
        f"Desde nuestra base en la Avenida de Santa Eugenia, 52, tardamos {d['minutos']} minutos en llegar a {n} en condiciones normales de tráfico. Al llamarnos te damos una hora concreta según dónde esté el técnico en ese momento, y te avisamos por teléfono o WhatsApp si surge un retraso.",
        f"<p>{d['llegar']}</p>"))
    av = "".join(f"<li>{a}</li>" for a in d["averias"])
    body.append(seccion("edificios", f"Edificios y averías típicas en {n}",
        f"Las averías dependen mucho de la edad y del tipo de edificio. En {n}, las que más vemos son {d['averias'][0][0].lower() + d['averias'][0][1:]} y {d['averias'][1][0].lower() + d['averias'][1][1:]}. Te explicamos por qué pasa y cómo lo solucionamos para que no se repita.",
        f"<p>{d['edificios']}</p><h3>Lo que más nos encontramos en {n}</h3><ul class=\"lista-check\">{av}</ul><p>{d['extra']}</p>"))
    body.append(seccion("consejos", f"Consejos para vecinos de {n}", d["consejo_resp"], d["consejo_body"]))
    body.append(seccion("mapa", f"Mapa de cobertura en {n}",
        f"El mapa muestra la posición aproximada de {n} respecto a nuestra base en Santa Eugenia y los anillos de tiempo de llegada orientativos. No usamos mapas interactivos para que la página cargue rápido. Para llegar a tu dirección exacta, llámanos o escríbenos por WhatsApp.",
        f'<figure class="mapa"><img src="{c.L("img/mapa-" + z + ".svg")}" width="760" height="440" alt="Mapa esquemático con la ubicación de {esc(n)} y la base de Hartes Rohr en Santa Eugenia" loading="lazy" decoding="async"><figcaption>Posición aproximada de {esc(n)} respecto a nuestra base. Tiempos orientativos.</figcaption></figure>'))
    body.append(seccion("resenas", f"Opiniones de clientes de {n}",
        f"Aquí recogemos reseñas verificadas de Google de clientes de {n}. No escribimos ni editamos opiniones: las copiamos tal cual de nuestra ficha de Google, con el nombre que el cliente muestra allí. Puedes leerlas todas, también las críticas, en la propia ficha.",
        resenas(3, n)))
    body.append(faqs_html(d["faqs"], f"Preguntas frecuentes en {n}",
        f"Estas son las preguntas que más nos hacen los vecinos de {n} cuando llaman por primera vez. Si tienes otra duda, llámanos al {TEL1}: te atendemos a cualquier hora, también de noche, en fin de semana y en festivos.", "faq"))
    body.append(seccion("cercanas", "Zonas cercanas",
        f"Además de {n}, trabajamos a diario en los barrios y municipios de alrededor. Si vives cerca del límite entre dos zonas, no te preocupes: el tiempo de llegada es parecido y el precio de salida, el mismo en todo el sureste de Madrid.",
        lista_zonas(c, VECINAS[z]) + f'<p><a href="{c.L("zonas/")}">Ver todas las zonas</a>.</p>'))
    body.append(cta(c, wa, f"¿Necesitas un fontanero o electricista en {n}?"))
    lb_area = {"@type": "Service", "@id": SITE + c.path + "#servicio", "name": f"Fontanero y electricista 24 h en {n}",
               "serviceType": "Fontanería, electricidad, calefacción y aire acondicionado", "provider": {"@id": SITE + "#negocio"},
               "areaServed": {"@type": "Place", "name": n, "geo": {"@type": "GeoCoordinates", "latitude": d["geo"][0], "longitude": d["geo"][1]}}}
    schema = [lb_area, faq_schema(d["faqs"])]
    doc = page(c, title=d["title"], desc=d["desc"], h1=f"Fontanero y electricista 24 h en {n}", crumbs=crumbs, wa=wa,
               hero_lead=d["respuesta"], hero_extra=confianza() + botones(wa), body="\n".join(body), schema_extra=schema)
    emit(c, doc, "0.8")

# ====================== ÍNDICE ZONAS ======================
c = Ctx("zonas/")
crumbs = [("Inicio", ""), ("Zonas", "zonas/")]
filas = "".join(f'<tr><th scope="row"><a href="{c.L("zonas/" + z + "/")}">{ZONAS[z]["nombre"]}</a></th><td>{ZONAS[z]["minutos"]} min</td></tr>' for z in ZONAS_ORDEN)
body = seccion("mapa", "Mapa de cobertura",
    "Tenemos la base en Santa Eugenia, en el distrito de Villa de Vallecas. Desde ahí cubrimos el sureste de Madrid y los municipios del corredor de la A-3 y el Henares. El anillo interior marca unos 15 minutos de trayecto y el exterior, unos 30. Fuera de estas zonas, pregúntanos.",
    f'<figure class="mapa"><img src="{c.L("img/mapa-cobertura.svg")}" width="760" height="440" alt="Mapa esquemático de las zonas donde trabaja Hartes Rohr alrededor de Santa Eugenia" fetchpriority="high" decoding="async"><figcaption>Mapa esquemático. Distancias y tiempos orientativos.</figcaption></figure>')
body += seccion("tiempos", "Tiempo de llegada por zona",
    "Estos son los tiempos de llegada aproximados desde Santa Eugenia en condiciones normales de tráfico. De noche suelen ser menores y en hora punta, algo mayores. Al llamarnos te damos siempre una hora concreta según dónde esté el técnico en ese momento.",
    f'<table class="tabla"><thead><tr><th scope="col">Zona</th><th scope="col">Llegada aproximada</th></tr></thead><tbody>{filas}</tbody></table>')
body += seccion("fuera", "¿Y si mi barrio no está en la lista?",
    "También trabajamos en el resto de Madrid capital y en otros municipios cercanos, sobre todo para trabajos programados. En urgencias damos prioridad al sureste, donde podemos llegar en unos 30 minutos. Llámanos, dinos tu dirección y te decimos con sinceridad si podemos llegar a tiempo.", "")
body += cta(c, "Hola, quiero saber si dais servicio en mi zona")
emit(c, page(c, title="Zonas: fontanero y electricista 24 h en el sureste de Madrid", desc="Fontanero y electricista 24 h en Vallecas, Moratalaz, Vicálvaro, Rivas, Coslada, San Fernando, Arganda y Getafe. Mapa de cobertura y tiempos de llegada.",
    h1="Zonas donde trabajamos: sureste de Madrid", crumbs=crumbs, hero_lead="Damos servicio de fontanería, electricidad, calefacción y aire acondicionado 24 horas en 12 barrios y municipios del sureste de Madrid, desde nuestra base en Santa Eugenia. A la mayoría llegamos en menos de 30 minutos. Elige tu zona para ver tiempos, averías típicas y preguntas frecuentes.",
    hero_extra=lista_zonas(c), body=body, wa="Hola, quiero saber si dais servicio en mi zona"), "0.8")

# ====================== ÍNDICE SERVICIOS ======================
c = Ctx("servicios/")
crumbs = [("Inicio", ""), ("Servicios", "servicios/")]
cortos = {s: re.split(r"(?<=\.) ", SERVICIOS[s]["lead"])[0] for s in SERV_ORDEN}
body = seccion("lista", "Todos nuestros servicios",
    "Hacemos fontanería, desatascos, electricidad, boletines eléctricos, calefacción, calentadores y calderas, aire acondicionado y reformas de baño y cocina. Las urgencias se atienden 24 horas. En cada servicio tienes averías habituales, cómo trabajamos, precios orientativos y preguntas frecuentes.",
    tarjetas_servicios(c, SERV_ORDEN, cortos))
body += seccion("urgente-o-no", "¿Es urgente o puede esperar?",
    "Es urgente si sale agua y no puedes cortarla, si te has quedado sin luz o sin agua caliente, si huele a quemado o si hay agua cerca de la instalación eléctrica. En esos casos llama. Lo demás, como cambiar un grifo o instalar un aire acondicionado, lo programamos con cita.", "")
body += cta(c, "Hola, necesito un fontanero o electricista")
emit(c, page(c, title="Servicios de fontanería, electricidad y clima 24 h", desc="Fontanería, desatascos, electricidad, boletín eléctrico, calefacción, calderas, aire acondicionado y reformas en Madrid. Urgencias 24 h. Tel. 912 80 25 16.",
    h1="Servicios de fontanería, electricidad, calefacción y aire acondicionado en Madrid", crumbs=crumbs,
    hero_lead="Somos fontaneros y electricistas con base en Santa Eugenia. Atendemos urgencias 24 horas en Madrid y llegamos en unos 30 minutos al sureste de la ciudad. Además de urgencias, hacemos instalaciones de aire acondicionado, boletines eléctricos y reformas de baño y cocina, siempre con precio antes de empezar.",
    hero_extra=confianza() + botones("Hola, necesito un fontanero o electricista"), body=body, wa="Hola, necesito un fontanero o electricista"), "0.9")

# ====================== INICIO ======================
import c_home
c = Ctx("")
wa_home = "Hola, necesito un fontanero o electricista urgente en Madrid"
emit(c, page(c, title="Fontanería, electricidad y aire 24 h en Madrid",
    desc="Fontanería, electricidad y aire acondicionado 24 h en Madrid. Llegada en unos 30 min en el sureste y precio cerrado antes de empezar. Tel. 912 80 25 16.",
    h1="Fontanería, electricidad y aire acondicionado 24 h en Madrid",
    hero_lead=c_home.HERO_LEAD, hero_extra=c_home.hero_extra(c), body=c_home.body(c), crumbs=[("Inicio", "")], wa=wa_home,
    schema_extra=[faq_schema(c_home.FAQ)]), "1.0")

# ====================== OFICIOS (paraguas) ======================
from c_oficios import OFICIOS
for of, d in OFICIOS.items():
    c = Ctx(f"{of}/")
    crumbs = [("Inicio", ""), (d["h1"].split(":")[0], c.path)]
    body = [seccion("servicios", "Servicios incluidos",
        f"Estos son los servicios de este oficio que hacemos en Madrid y la Comunidad de Madrid. Cada uno tiene su página con averías habituales, cómo trabajamos, precios orientativos y preguntas frecuentes. Si no sabes cuál es el tuyo, llámanos y te lo decimos en un minuto.",
        tarjetas_servicios(c, [x for x, _ in d["servicios"]], dict(d["servicios"])))]
    if d.get("extra"):
        body.append(seccion("tambien", "También hacemos",
            "Además de las urgencias y los boletines, hacemos trabajos programados de electricidad para viviendas, comunidades, oficinas y locales. Te damos presupuesto cerrado por partidas tras visitar la instalación, y planificamos el trabajo para que estés sin luz el menor tiempo posible.",
            "".join(f"<h3>{t}</h3><p>{x}</p>" for t, x in d["extra"])))
    body.append(seccion("tecnico", d["tecnico"][0], d["tecnico"][1], ""))
    body.append(seccion("zonas", "Dónde damos el servicio",
        "Trabajamos en Madrid capital y en toda la Comunidad de Madrid desde nuestra base en Santa Eugenia. En el sureste llegamos en unos 30 minutos a las urgencias; en el resto te damos la hora exacta al llamar. Estas son las zonas donde más trabajamos.",
        lista_zonas(c)))
    body.append(faqs_html(d["faqs"], "Preguntas frecuentes",
        "Respuestas cortas a las dudas que más nos plantean sobre este oficio. Si la tuya no aparece, llámanos al 912 80 25 16 a cualquier hora y te respondemos al momento, sin compromiso."))
    body.append(cta(c, d["wa"]))
    emit(c, page(c, title=d["title"], desc=d["desc"], h1=d["h1"], crumbs=crumbs, wa=d["wa"], hero_lead=d["lead"],
        hero_extra=confianza() + botones(d["wa"]), body="\n".join(body),
        schema_extra=[service_schema(d["h1"], c.path, d["lead"]), faq_schema(d["faqs"])]), "0.9")

# ====================== PRECIOS ======================
c = Ctx("precios/")
crumbs = [("Inicio", ""), ("Precios", "precios/")]
body = []
for s in SERV_ORDEN:
    sv = SERVICIOS[s]
    body.append(f'<section class="seccion" aria-labelledby="p-{s}"><div class="contenedor estrecho"><h2 id="p-{s}">{SERV_NOMBRE[s]}</h2><p class="respuesta">{sv["precio_resp"]}</p>{tabla_precios(sv["precios"])}<p><a href="{c.L("servicios/" + s + "/")}">Ver el servicio de {SERV_NOMBRE[s].lower()}</a></p></div></section>')
faq_precios = [("¿Cobráis por ir a dar presupuesto?", "[CONDICIONES DE PRESUPUESTO A CONFIRMAR]. En urgencias, la salida y el diagnóstico tienen un precio que te decimos por teléfono antes de ir."),
               ("¿Los precios llevan IVA?", "[IVA INCLUIDO O NO: A CONFIRMAR]. En la factura siempre aparece desglosado."),
               ("¿Por qué una urgencia nocturna cuesta más?", "Porque el técnico trabaja fuera de su jornada, de noche o en festivo. El recargo te lo decimos al llamar, antes de salir."),
               ("¿El precio puede cambiar una vez allí?", "El precio que te damos tras ver la avería es el que pagas. Si al abrir aparece algo distinto, paramos y te damos un nuevo precio antes de seguir.")]
intro = seccion("como-calculamos", "Cómo calculamos el precio",
    "El precio de cada trabajo se compone de la salida o desplazamiento, la mano de obra según el tiempo y el material. A eso se suma un recargo cuando el aviso es de noche, en fin de semana o en festivo. Te damos siempre el precio cerrado tras ver la avería y antes de empezar.",
    "<h3>Qué incluye</h3><ul class=\"lista-check\"><li>Desplazamiento a tu domicilio dentro de nuestras zonas.</li><li>Diagnóstico de la avería.</li><li>Mano de obra del trabajo acordado.</li><li>Pruebas de funcionamiento y limpieza de la zona.</li><li>Factura.</li></ul><h3>Qué encarece una urgencia nocturna</h3><ul><li>Horario: de [HORARIO NOCTURNO A CONFIRMAR], fines de semana y festivos.</li><li>Materiales que no llevamos en la furgoneta y hay que conseguir de urgencia.</li><li>Trabajos que exigen dos técnicos o maquinaria (bajantes, arquetas).</li><li>Accesos difíciles: patios, cubiertas, falsos techos.</li></ul>")
body.insert(0, intro)
body.append(seccion("garantia", "Garantía", f"Todos nuestros trabajos tienen garantía por escrito en mano de obra y material. Duración: [DATO REAL PENDIENTE]. Si algo falla por nuestro trabajo dentro de ese plazo, volvemos y lo arreglamos sin coste. La garantía del fabricante de los equipos se suma a la nuestra.", ""))
body.append(faqs_html(faq_precios, "Preguntas sobre precios", "Estas son las dudas más comunes sobre cómo cobramos. Nuestra norma es simple: nunca empezamos un trabajo sin que sepas antes lo que vas a pagar y sin que des tu visto bueno. Si algo cambia durante la reparación, paramos y te lo decimos."))
body.append(cta(c, "Hola, quiero un presupuesto"))
emit(c, page(c, title="Precios de fontanero y electricista en Madrid 24 h", desc="Precios orientativos de fontanería, desatascos, electricidad, calefacción y aire en Madrid. Qué incluyen y qué encarece una urgencia nocturna.",
    h1="Precios y garantía: fontanería, electricidad y climatización en Madrid", crumbs=crumbs,
    hero_lead="Estos son nuestros rangos de precio orientativos por servicio. Son de referencia: el precio exacto depende de la avería, el material y la hora, y te lo damos cerrado antes de empezar. Las urgencias de noche, en fin de semana y en festivos tienen un recargo que te decimos al llamar.",
    body="\n".join(body), schema_extra=[faq_schema(faq_precios)], wa="Hola, quiero un presupuesto"), "0.8")

# ====================== OPINIONES ======================
c = Ctx("opiniones/")
crumbs = [("Inicio", ""), ("Opiniones", "opiniones/")]
body = seccion("google", "Reseñas verificadas de Google",
    f"Nuestra valoración en Google es de {RATING_HTML}. Aquí mostramos una selección copiada tal cual de nuestra ficha. No escribimos, pagamos ni filtramos opiniones. En la ficha de Google puedes leerlas todas, incluidas las críticas, y ver cómo respondemos a cada una.",
    resenas(6))
casos = "".join(f'<article class="caso"><h3>[CASO REAL {i}: título, barrio y servicio]</h3><div class="rejilla-2">{foto(f"caso {i} antes", f"Caso real {i}, antes del trabajo")}{foto(f"caso {i} después", f"Caso real {i}, después del trabajo")}</div><p>[CASO REAL {i}: qué pasaba, qué hicimos y cuánto se tardó]</p></article>' for i in (1, 2, 3))
body += oculta(seccion("casos", "Casos reales: antes y después",
    "Estos son trabajos reales con fotos del antes y el después, publicados con permiso del cliente. En cada caso contamos qué le pasaba, en qué barrio, qué hicimos y cuánto tardamos. Es la mejor forma de que veas cómo trabajamos antes de llamarnos.", casos), "Casos reales con fotos")
body += seccion("deja-resena", "¿Ya has trabajado con nosotros?",
    "Si te hemos hecho un trabajo, nos ayuda mucho que dejes tu opinión en Google, sea buena o mala. Leemos todas y respondemos a cada una. Las críticas nos sirven para mejorar, y las buenas ayudan a que otros vecinos nos encuentren cuando tienen una urgencia.",
    f'<p><a class="btn btn-claro" href="{GMB}" target="_blank" rel="noopener">Dejar una reseña en Google</a> <!-- URL DE RESEÑA A CONFIRMAR --></p>')
body += cta(c, "Hola, he visto vuestras opiniones y necesito un presupuesto")
emit(c, page(c, title="Opiniones de clientes de Hartes Rohr | Reseñas Google", desc="Reseñas verificadas de Google de clientes de Hartes Rohr y casos reales de antes y después en fontanería, electricidad y climatización en Madrid.",
    h1="Opiniones de clientes y casos reales", crumbs=crumbs,
    hero_lead=f"Las opiniones de nuestros clientes están en Google, donde cualquiera puede comprobarlas. Tenemos una valoración de {RATING_HTML}. En esta página recogemos algunas reseñas tal cual y casos reales de trabajos con fotos del antes y el después, publicados con permiso.",
    body=body, wa="Hola, he visto vuestras opiniones y necesito un presupuesto"), "0.7")

# ====================== COMUNIDADES Y EMPRESAS ======================
c = Ctx("comunidades-y-empresas/")
crumbs = [("Inicio", ""), ("Comunidades y empresas", "comunidades-y-empresas/")]
wa_ce = "Hola, soy administrador de fincas o empresa y quiero información"
faq_ce = [("¿Facturáis a la comunidad o a la empresa?", "Sí, con los datos fiscales de la comunidad o la empresa y el visto bueno del administrador o responsable."),
          ("¿Tenéis contratos de mantenimiento?", "Sí, adaptados a cada edificio o local: revisiones periódicas y prioridad en urgencias. [CONDICIONES A CONFIRMAR]"),
          ("¿Trabajáis fuera del horario comercial?", "Sí. En locales y oficinas podemos trabajar antes de abrir, después de cerrar o en fin de semana."),
          ("¿Tenéis seguro de responsabilidad civil?", "[SEGURO DE RESPONSABILIDAD CIVIL A CONFIRMAR]."),
          ("¿Dais informe del trabajo realizado?", "Sí, con fotos y descripción, para el administrador, la junta o la aseguradora.")]
body = seccion("comunidades", "Para administradores de fincas y comunidades",
    "Atendemos las averías de las zonas comunes: bajantes y arquetas, montantes de agua, cuartos de contadores, alumbrado de portal y garaje, bombas de achique y fugas que afectan a varias viviendas. Llegamos en unos 30 minutos al sureste de Madrid y te enviamos informe con fotos del trabajo.",
    "<ul class=\"lista-check\"><li>Teléfono 24 horas para incidencias de la comunidad.</li><li>Factura a nombre de la comunidad con el visto bueno del administrador.</li><li>Informe con fotos para la junta y para el seguro.</li><li>Limpiezas preventivas de bajantes y arquetas.</li><li>Revisión de alumbrado y cuadros de zonas comunes.</li></ul>")
body += seccion("comercios", "Para comercios, oficinas y naves",
    "Una avería en un local cuesta ventas. Por eso trabajamos fuera de horario cuando hace falta: antes de abrir, al cerrar o en fin de semana. Hacemos fontanería, desatascos, electricidad, boletines para locales y mantenimiento de aire acondicionado en comercios, hostelería, oficinas y naves del sureste de Madrid.",
    "<ul class=\"lista-check\"><li>Desatascos de cocinas y aseos en hostelería.</li><li>Averías eléctricas, cuadros y alumbrado.</li><li>Mantenimiento de climatización antes de verano e invierno.</li><li>Boletín eléctrico para apertura o cambio de actividad.</li></ul>")
body += seccion("mantenimiento", "Mantenimiento preventivo",
    "El mantenimiento preventivo evita la mayoría de urgencias caras. Proponemos un calendario adaptado a cada edificio o local: revisión de bajantes y arquetas, comprobación de cuadros eléctricos y alumbrado, y limpieza de equipos de aire acondicionado. Te damos un precio cerrado al año y prioridad en urgencias.",
    "<p>[CONDICIONES Y PRECIO DEL MANTENIMIENTO A CONFIRMAR]</p>")
body += faqs_html(faq_ce, "Preguntas de administradores y empresas", "Estas son las preguntas que nos hacen los administradores de fincas, presidentes de comunidad y responsables de locales antes de trabajar con nosotros. Si necesitas algo concreto para tu edificio o negocio, escríbenos y te preparamos una propuesta a medida.")
body += cta(c, wa_ce, "¿Gestionas una comunidad o un negocio?", "Pídenos una propuesta de mantenimiento o guarda nuestro teléfono para las urgencias. Atendemos 24 horas.")
emit(c, page(c, title="Fontanero y electricista para comunidades y empresas", desc="Mantenimiento y urgencias 24 h para administradores de fincas, comunidades, comercios, oficinas y naves del sureste de Madrid. Informe con fotos.",
    h1="Mantenimiento y urgencias para comunidades y empresas en Madrid", crumbs=crumbs,
    hero_lead="Trabajamos para administradores de fincas, comunidades de vecinos, comercios, oficinas y naves del sureste de Madrid. Atendemos urgencias 24 horas en zonas comunes y locales, y proponemos mantenimiento preventivo de fontanería, electricidad y climatización. Facturamos a la comunidad o a la empresa y enviamos informe con fotos.",
    hero_extra=botones(wa_ce), body=body, schema_extra=[faq_schema(faq_ce)], wa=wa_ce), "0.7")

# ====================== SOBRE NOSOTROS ======================
c = Ctx("sobre-nosotros/")
crumbs = [("Inicio", ""), ("Sobre nosotros", "sobre-nosotros/")]
body = seccion("nombre", "Por qué nos llamamos Hartes Rohr",
    "«Hartes Rohr» significa «tubería rígida» en alemán. Elegimos el nombre por lo que representa: rigor, solidez y trabajo bien hecho, como una buena instalación. Sabemos que no es fácil de recordar ni de escribir, por eso siempre lo acompañamos de lo que hacemos: fontaneros y electricistas 24 h en Madrid. Si lo buscas, escribe «Hartes Rohr fontanero».",
    "<p>[ORIGEN DE «HARTES» Y DEL NOMBRE A CONFIRMAR POR LA EMPRESA]</p>")
body += seccion("quienes", "Quiénes somos",
    "Somos Hartes Rohr Servicios SL, una empresa de fontanería, electricidad, calefacción y aire acondicionado constituida en julio de 2024. Tenemos la base en la Avenida de Santa Eugenia, 52, en Villa de Vallecas, y trabajamos sobre todo en el sureste de Madrid, donde llegamos en unos 30 minutos a las urgencias.",
    "<p>[EQUIPO: nombres, oficios y fotos reales del equipo A CONFIRMAR]</p>" + foto("equipo de Hartes Rohr junto a la furgoneta", "Equipo de Hartes Rohr en Santa Eugenia"))
body += seccion("como", "Llegar rápido, explicar y dejarlo limpio",
    "Respondemos a cualquier hora, te decimos cuándo llegamos y te damos el precio antes de tocar nada. Explicamos qué hacemos y por qué, dejamos la zona limpia y entregamos factura. Es lo que más repiten nuestros clientes en Google: llegamos rápido, trabajamos limpio y el precio es razonable.",
    "")
body += seccion("datos", "Datos de la empresa",
    "Estos son nuestros datos oficiales. Los usamos igual en la web, en Google y en las facturas, para que puedas comprobar quiénes somos. Si necesitas cualquier documento para tu comunidad, tu empresa o tu seguro, pídenoslo por correo y te lo enviamos.",
    f"<dl class=\"datos\"><dt>Nombre comercial</dt><dd>Hartes Rohr</dd><dt>Razón social</dt><dd>Hartes Rohr Servicios SL</dd><dt>CIF</dt><dd>B19923119</dd><dt>Constitución</dt><dd>Julio de 2024</dd><dt>Dirección</dt><dd>Avda. de Santa Eugenia, 52, 28031 Madrid (Villa de Vallecas)</dd><dt>Teléfono</dt><dd><a href=\"{TEL1_HREF}\" data-evento=\"llamada\">{TEL1}</a></dd><dt>Móvil y WhatsApp</dt><dd>{TEL2}</dd><dt>Email</dt><dd><a href=\"mailto:{EMAIL}\">{EMAIL}</a></dd><dt>Horario</dt><dd>24 horas, 365 días</dd><dt>Google</dt><dd><a href=\"{GMB}\" target=\"_blank\" rel=\"noopener\">{RATING_HTML}</a></dd><dt>Certificaciones</dt><dd>[CERTIFICADO A CONFIRMAR: instalador electricista, gas, gases fluorados]</dd></dl>")
body += cta(c, wa_home)
emit(c, page(c, title="Sobre Hartes Rohr: fontaneros de Santa Eugenia 24 h", desc="Quiénes somos: Hartes Rohr Servicios SL, fontaneros y electricistas 24 h con base en Santa Eugenia (Madrid). Qué significa Hartes Rohr.",
    h1="Sobre Hartes Rohr", crumbs=crumbs,
    hero_lead="Hartes Rohr es una empresa de fontaneros y electricistas con base en Santa Eugenia, Villa de Vallecas. Nació en julio de 2024 y atiende urgencias de fontanería, electricidad, calefacción y aire acondicionado las 24 horas en Madrid, con llegada en unos 30 minutos al sureste de la ciudad.",
    body=body, wa=wa_home), "0.6")

# ====================== GUÍAS ======================
for g in GUIAS:
    d = GUIAS[g]
    c = Ctx(f"guias/{g}/")
    crumbs = [("Inicio", ""), ("Guías", "guias/"), (d["h1"], c.path)]
    body = []
    for hid, h2, resp, cuerpo in d["secciones"]:
        body.append(seccion(hid, h2, resp, cuerpo))
    sv = d["servicio"]
    body.append(seccion("ayuda", "¿Necesitas que lo hagamos nosotros?",
        f"Si prefieres que lo resuelva un profesional o el problema no se arregla siguiendo esta guía, llámanos. Nuestro servicio de {SERV_NOMBRE[sv].lower()} funciona las 24 horas en Madrid, con llegada en unos 30 minutos al sureste y precio antes de empezar.",
        f'<p><a href="{c.L("servicios/" + sv + "/")}">Ver el servicio de {SERV_NOMBRE[sv].lower()}</a> · <a href="{c.L("precios/")}">Precios orientativos</a></p>'))
    body.append(faqs_html(d["faqs"], "Preguntas frecuentes"))
    body.append(cta(c, d["wa"]))
    art = {"@type": "Article", "headline": d["h1"], "description": d["desc"], "inLanguage": "es-ES",
           "datePublished": LASTMOD, "dateModified": LASTMOD, "author": {"@id": SITE + "#organizacion"},
           "publisher": {"@id": SITE + "#organizacion"}, "image": SITE + "img/og.jpg", "mainEntityOfPage": SITE + c.path,
           "about": {"@id": SITE + "servicios/" + sv + "/#servicio"}}
    doc = page(c, title=d["title"], desc=d["desc"], h1=d["h1"], crumbs=crumbs, wa=d["wa"], hero_lead=d["lead"],
               hero_extra=f'<p class="meta-guia">Guía de Hartes Rohr · Actualizada el 17 de diciembre de 2026</p>', body="\n".join(body),
               schema_extra=[art, faq_schema(d["faqs"])], og_type="article")
    emit(c, doc, "0.6")

c = Ctx("guias/")
crumbs = [("Inicio", ""), ("Guías", "guias/")]
lis = "".join(f'<li class="tarjeta"><h3><a href="{c.L("guias/" + g + "/")}">{GUIAS[g]["h1"]}</a></h3><p>{re.split(r"(?<=\.) ", GUIAS[g]["lead"])[0]}</p></li>' for g in GUIAS)
body = seccion("lista", "Todas las guías",
    "Estas guías responden a las dudas que más nos plantean los clientes. Están escritas por nuestros técnicos, en lenguaje claro, para que sepas qué hacer en los primeros minutos de una avería, qué puedes arreglar tú y cuándo conviene llamar a un profesional. Cada una enlaza al servicio relacionado.",
    f'<ul class="tarjetas">{lis}</ul>')
body += cta(c, wa_home)
emit(c, page(c, title="Guías de fontanería, electricidad y clima | Hartes Rohr", desc="Guías prácticas: qué hacer si se inunda el baño, por qué salta el diferencial, cómo purgar un radiador, precio de un desatasco y más.",
    h1="Guías prácticas de fontanería, electricidad y climatización", crumbs=crumbs,
    hero_lead="Guías cortas y prácticas para resolver o entender las averías más comunes en casa: inundaciones, diferenciales que saltan, radiadores fríos, aire acondicionado, desatascos y boletín eléctrico. Si después de leerlas necesitas ayuda, llámanos al 912 80 25 16 a cualquier hora.",
    body=body, wa=wa_home), "0.6")

# ====================== CONTACTO ======================
c = Ctx("contacto/")
crumbs = [("Inicio", ""), ("Contacto", "contacto/")]
opts = "".join(f"<option>{SERV_NOMBRE[s]}</option>" for s in SERV_ORDEN) + "<option>Mantenimiento para comunidad o empresa</option><option>Otro</option>"
form = f'''<!-- FORMULARIO: funciona con Netlify Forms (data-netlify="true"). Para usar Formspree, borra data-netlify
     y netlify-honeypot y cambia action por: action="https://formspree.io/f/TU_ID". Para otro servicio, pon su URL en action.
     Netlify admite adjuntos de hasta 8 MB por envío. -->
<form class="formulario" name="contacto" method="POST" action="/contacto/gracias/" data-netlify="true" netlify-honeypot="bot-field" enctype="multipart/form-data" data-evento="formulario">
<input type="hidden" name="form-name" value="contacto">
<p class="oculto"><label>No rellenes este campo: <input name="bot-field"></label></p>
<div class="campo"><label for="f-nombre">Nombre</label><input id="f-nombre" name="nombre" type="text" autocomplete="name" required maxlength="80"></div>
<div class="campo"><label for="f-tel">Teléfono</label><input id="f-tel" name="telefono" type="tel" autocomplete="tel" inputmode="tel" required pattern="(\\+34|0034)?[ ]?[6789][0-9 ]{{8,11}}" title="Teléfono español de 9 cifras, por ejemplo 612 345 678"></div>
<div class="campo"><label for="f-serv">Servicio</label><select id="f-serv" name="servicio" required><option value="">Elige un servicio</option>{opts}</select></div>
<div class="campo"><label for="f-cp">Código postal</label><input id="f-cp" name="codigo_postal" type="text" inputmode="numeric" autocomplete="postal-code" required pattern="(28|19|45)[0-9]{{3}}" maxlength="5" title="Código postal de 5 cifras de la zona de Madrid"></div>
<fieldset class="campo"><legend>¿Es urgente?</legend><label class="radio"><input type="radio" name="urgente" value="si" required> Sí</label><label class="radio"><input type="radio" name="urgente" value="no"> No</label></fieldset>
<div class="campo"><label for="f-desc">Describe qué pasa</label><textarea id="f-desc" name="descripcion" rows="5" required maxlength="2000"></textarea></div>
<div class="campo"><label for="f-foto">Foto de la avería (opcional)</label><input id="f-foto" name="foto" type="file" accept="image/*"></div>
<div class="campo campo--check"><input id="f-priv" name="privacidad" type="checkbox" required><label for="f-priv">He leído y acepto la <a href="{c.L("politica-de-privacidad/")}">política de privacidad</a>.</label></div>
<p class="nota">Si es urgente, no esperes al correo: llama al <a href="{TEL1_HREF}" data-evento="llamada">{TEL1}</a>.</p>
<button class="btn btn-llamar btn-grande" type="submit" data-evento="formulario">Enviar solicitud</button>
</form>'''
wa_c = "Hola, quiero pedir un presupuesto"
body = seccion("formas", "Cómo contactar",
    "Para urgencias, llama al 912 80 25 16 o escribe por WhatsApp al 679 18 56 33: atendemos 24 horas, los 365 días. Para presupuestos que no corren prisa, usa el formulario o escribe a info@hartesrohr.com y te respondemos lo antes posible con precio y disponibilidad.",
    f'<dl class="datos"><dt>Teléfono 24 h</dt><dd><a href="{TEL1_HREF}" data-evento="llamada">{TEL1}</a></dd><dt>Móvil y WhatsApp</dt><dd><a href="{TEL2_HREF}" data-evento="llamada">{TEL2}</a> · <a href="{esc(wa_url(wa_c))}" data-evento="whatsapp" target="_blank" rel="noopener">Abrir WhatsApp</a></dd><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd><dt>Dirección</dt><dd>Avda. de Santa Eugenia, 52, 28031 Madrid (Villa de Vallecas)</dd><dt>Horario</dt><dd>24 horas, 365 días</dd></dl>')
body += seccion("formulario", "Pide presupuesto",
    "Rellena el formulario con tu nombre, teléfono, servicio y código postal, y cuéntanos qué pasa. Si adjuntas una foto, podemos darte una idea del precio antes de ir. Te llamamos para confirmar. Tus datos solo se usan para atender tu solicitud.", form)
body += seccion("mapa", "Dónde estamos",
    "Nuestra base está en la Avenida de Santa Eugenia, 52, en el barrio de Santa Eugenia (Villa de Vallecas), junto a la A-3 y a la estación de Cercanías de Santa Eugenia. No es una tienda: desde aquí salimos a los domicilios. Para trabajos y presupuestos, llámanos o escríbenos.",
    f'<figure class="mapa"><img src="{c.L("img/mapa-cobertura.svg")}" width="760" height="440" alt="Mapa esquemático con la base de Hartes Rohr en Santa Eugenia y las zonas que cubre" loading="lazy" decoding="async"></figure><p><a href="{GMB}" target="_blank" rel="noopener">Ver en Google Maps</a> <!-- URL DE LA FICHA A CONFIRMAR --></p>')
emit(c, page(c, title="Contacto: fontanero y electricista 24 h | Hartes Rohr", desc="Contacta con Hartes Rohr: 912 80 25 16 (24 h), WhatsApp 679 18 56 33 o formulario de presupuesto. Avda. de Santa Eugenia, 52, Madrid.",
    h1="Contacto", crumbs=crumbs, hero_lead="Llámanos al 912 80 25 16 o escríbenos por WhatsApp al 679 18 56 33 a cualquier hora. Para presupuestos sin prisa, rellena el formulario. Estamos en la Avenida de Santa Eugenia, 52, 28031 Madrid, y salimos a domicilio en todo el sureste de Madrid.",
    hero_extra=botones(wa_c), body=body, wa=wa_c), "0.8")

c = Ctx("contacto/gracias/")
emit(c, page(c, title="Solicitud recibida | Hartes Rohr", desc="Hemos recibido tu solicitud. Te llamaremos lo antes posible. Si es urgente, llama al 912 80 25 16.",
    h1="Hemos recibido tu solicitud", crumbs=[("Inicio", ""), ("Contacto", "contacto/"), ("Gracias", "contacto/gracias/")],
    hero_lead="Gracias. Te llamaremos lo antes posible para confirmar el precio y la hora. Si es una urgencia, no esperes: llama ahora al 912 80 25 16 o escríbenos por WhatsApp al 679 18 56 33.",
    hero_extra=botones(wa_c), body="", noindex=True, wa=wa_c), sitemap=False)

# ====================== LEGALES ======================
legal = "<p class=\"aviso-revisar\">[REVISAR CON ASESOR LEGAL]</p>"
c = Ctx("aviso-legal/")
txt = f'''{legal}
<h2>Datos del titular</h2>
<p>En cumplimiento del artículo 10 de la Ley 34/2002, de 11 de julio, de Servicios de la Sociedad de la Información y de Comercio Electrónico (LSSI-CE), se informa:</p>
<ul><li>Titular: Hartes Rohr Servicios SL (sociedad unipersonal)</li><li>CIF: B19923119</li><li>Domicilio: Avda. de Santa Eugenia, 52, 28031 Madrid</li><li>Teléfono: {TEL1} · Email: {EMAIL}</li>
<li>Datos registrales: inscrita en el Registro Mercantil de Madrid, [TOMO, FOLIO, HOJA E INSCRIPCIÓN A CONFIRMAR]</li>
<li>Habilitaciones profesionales: [CERTIFICADO A CONFIRMAR: nº de empresa instaladora en el registro de la Comunidad de Madrid]</li></ul>
<h2>Objeto</h2><p>Este sitio web informa de los servicios de fontanería, electricidad, calefacción y aire acondicionado de Hartes Rohr y permite contactar con la empresa. El acceso es gratuito y supone la aceptación de este aviso.</p>
<h2>Propiedad intelectual</h2><p>Los textos, imágenes, logotipos y diseño de esta web pertenecen a Hartes Rohr Servicios SL o se usan con permiso. No se pueden reproducir sin autorización. Las reseñas mostradas proceden de Google y pertenecen a sus autores.</p>
<h2>Responsabilidad</h2><p>Los precios publicados son orientativos y no constituyen oferta vinculante. El precio de cada trabajo se comunica al cliente antes de empezar. La empresa no responde del contenido de webs de terceros enlazadas.</p>
<h2>Legislación y jurisdicción</h2><p>Se aplica la legislación española. Para cualquier controversia, las partes se someten a los juzgados y tribunales que correspondan según la normativa de consumidores y usuarios.</p>'''
emit(c, page(c, title="Aviso legal | Hartes Rohr", desc="Aviso legal de Hartes Rohr Servicios SL, CIF B19923119, Avda. de Santa Eugenia, 52, 28031 Madrid. Información según la LSSI-CE.",
    h1="Aviso legal", crumbs=[("Inicio", ""), ("Aviso legal", "aviso-legal/")], body=f'<div class="contenedor estrecho legal">{txt}</div>'), "0.2")

c = Ctx("politica-de-privacidad/")
txt = f'''{legal}
<h2>Responsable del tratamiento</h2><p>Hartes Rohr Servicios SL, CIF B19923119, Avda. de Santa Eugenia, 52, 28031 Madrid. Email: {EMAIL}. Teléfono: {TEL1}.</p>
<h2>Qué datos tratamos y para qué</h2><p>Tratamos los datos que nos facilitas por teléfono, WhatsApp, email o el formulario (nombre, teléfono, código postal, dirección, descripción y fotos de la avería) para atender tu solicitud, darte presupuesto, realizar el servicio y facturarlo.</p>
<h2>Base legal</h2><p>La aplicación de medidas precontractuales y la ejecución del contrato de servicio que solicitas (art. 6.1.b RGPD) y el cumplimiento de obligaciones legales, como las fiscales (art. 6.1.c RGPD). La analítica web solo se usa con tu consentimiento (art. 6.1.a RGPD).</p>
<h2>Conservación</h2><p>Conservamos los datos mientras dure la relación y, después, durante los plazos legales de prescripción y los exigidos por la normativa fiscal.</p>
<h2>Destinatarios</h2><p>No cedemos tus datos a terceros salvo obligación legal. Usamos proveedores que tratan datos por nuestra cuenta: alojamiento web y formularios [PROVEEDOR A CONFIRMAR: Netlify u otro], correo electrónico [PROVEEDOR A CONFIRMAR] y, si aceptas cookies, Google Analytics. Algunos pueden estar fuera del Espacio Económico Europeo con las garantías adecuadas.</p>
<h2>Tus derechos</h2><p>Puedes ejercer los derechos de acceso, rectificación, supresión, oposición, limitación y portabilidad escribiendo a {EMAIL} con copia de tu documento de identidad. Si crees que no hemos atendido bien tu petición, puedes reclamar ante la Agencia Española de Protección de Datos (aepd.es).</p>'''
emit(c, page(c, title="Política de privacidad | Hartes Rohr", desc="Cómo trata Hartes Rohr Servicios SL tus datos personales: finalidad, base legal, conservación y cómo ejercer tus derechos.",
    h1="Política de privacidad", crumbs=[("Inicio", ""), ("Política de privacidad", "politica-de-privacidad/")], body=f'<div class="contenedor estrecho legal">{txt}</div>'), "0.2")

c = Ctx("politica-de-cookies/")
txt = f'''{legal}
<h2>Qué son las cookies</h2><p>Son pequeños archivos que una web guarda en tu navegador. Algunas son necesarias para que funcione y otras sirven para medir cómo se usa.</p>
<h2>Qué cookies usamos</h2>
<table class="tabla"><thead><tr><th scope="col">Nombre</th><th scope="col">Tipo</th><th scope="col">Finalidad</th><th scope="col">Duración</th></tr></thead><tbody>
<tr><th scope="row">hr-cookies (almacenamiento local)</th><td>Técnica, propia</td><td>Recordar si aceptaste o rechazaste la analítica</td><td>Hasta que la borres</td></tr>
<tr><th scope="row">_ga, _ga_*</th><td>Analítica, de Google (solo si aceptas)</td><td>Medir visitas y uso de la web de forma agregada</td><td>Hasta 2 años</td></tr>
</tbody></table>
<p>Si no aceptas, no se carga Google Analytics ni se instala ninguna cookie de analítica. [REVISAR LISTADO DEFINITIVO DE COOKIES CON ASESOR LEGAL]</p>
<h2>Cómo cambiar tu elección</h2><p>Puedes cambiarla en cualquier momento con el botón «Configurar cookies» del pie de página, o borrando los datos de este sitio en tu navegador.</p>
<h2>Más información</h2><p>Consulta la <a href="{c.L("politica-de-privacidad/")}">política de privacidad</a> o escríbenos a {EMAIL}.</p>'''
emit(c, page(c, title="Política de cookies | Hartes Rohr", desc="Qué cookies usa la web de Hartes Rohr, para qué sirven y cómo aceptar, rechazar o cambiar tu elección en cualquier momento.",
    h1="Política de cookies", crumbs=[("Inicio", ""), ("Política de cookies", "politica-de-cookies/")], body=f'<div class="contenedor estrecho legal">{txt}</div>'), "0.2")

# ====================== 404 ======================
c = Ctx("404.html", absolute=True)
c.path = "404.html"
body = seccion("servicios", "Quizá buscabas uno de estos servicios",
    "Puede que la página haya cambiado de dirección al renovar la web. Aquí tienes todos nuestros servicios. Si tienes una urgencia, no pierdas tiempo buscando: llama al 912 80 25 16 o escribe por WhatsApp al 679 18 56 33, atendemos 24 horas.",
    tarjetas_servicios(c) + lista_zonas(c))
doc = page(c, title="Página no encontrada | Hartes Rohr", desc="Esta página no existe. Si tienes una urgencia de fontanería o electricidad, llama al 912 80 25 16, 24 h.",
    h1="No encontramos esta página", hero_lead="La dirección no existe o ha cambiado. Si tienes una avería, llámanos ahora al 912 80 25 16: atendemos 24 horas, los 365 días, y llegamos en unos 30 minutos al sureste de Madrid.",
    hero_extra=botones(wa_home), body=body, noindex=True, wa=wa_home)
with open(os.path.join(OUT, "404.html"), "w", encoding="utf-8") as f:
    f.write(doc)

# ====================== ROBOTS Y CABECERAS (según PREVIEW) ======================
if PREVIEW:
    robots_txt = f"""# {AUTORIA}
# VISTA PREVIA: prohibido indexar, copiar o usar este contenido para entrenar modelos de IA.
User-agent: *
Disallow: /
"""
    bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "anthropic-ai", "PerplexityBot",
            "Google-Extended", "CCBot", "Bytespider", "Applebot-Extended", "meta-externalagent", "Amazonbot", "cohere-ai", "Diffbot", "Omgilibot"]
    robots_txt += "".join(f"\nUser-agent: {b}\nDisallow: /\n" for b in bots)
    xrobots = "noindex, nofollow, noarchive, noai, noimageai"
else:
    robots_txt = f"""# {AUTORIA}
# Se permite todo, incluidos los rastreadores de buscadores e inteligencia artificial.
User-agent: *
Allow: /
Disallow: /contacto/gracias/
""" + "".join(f"\nUser-agent: {b}\nAllow: /\n" for b in ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "PerplexityBot", "Google-Extended"]) + "\nSitemap: https://hartesrohr.com/sitemap.xml\n"
    xrobots = None
open(os.path.join(OUT, "robots.txt"), "w").write(robots_txt)
os.makedirs(os.path.join(OUT, ".well-known"), exist_ok=True)
_tdm = os.path.join(OUT, ".well-known", "tdmrep.json")
if PREVIEW:
    open(_tdm, "w").write('[{"location": "/*", "tdm-reservation": 1}]\n')
elif os.path.exists(_tdm):
    os.remove(_tdm)
h = open(os.path.join(OUT, "_headers")).read()
h = re.sub(r"\n  X-Robots-Tag: [^\n]*(?=\n  X-Content)", "", h)
if xrobots:
    h = h.replace("/*\n", f"/*\n  X-Robots-Tag: {xrobots}\n", 1)
open(os.path.join(OUT, "_headers"), "w").write(h)
ht = open(os.path.join(OUT, ".htaccess")).read()
ht = re.sub(r"\n# VISTA-PREVIA-INICIO.*?# VISTA-PREVIA-FIN", "", ht, flags=re.S)
if xrobots:
    ht += f'\n# VISTA-PREVIA-INICIO (se quita solo al poner PREVIEW = False)\n<IfModule mod_headers.c>\nHeader set X-Robots-Tag "{xrobots}"\n</IfModule>\n# VISTA-PREVIA-FIN'
open(os.path.join(OUT, ".htaccess"), "w").write(ht)

# ====================== SITEMAP ======================
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for p, pr in sorted(URLS, key=lambda x: (-float(x[1]), x[0])):
    sm.append(f"<url><loc>{SITE}{p}</loc><lastmod>{LASTMOD}</lastmod><priority>{pr}</priority></url>")
sm.append("</urlset>")
open(os.path.join(OUT, "sitemap.xml"), "w").write("\n".join(sm) + "\n")

# ====================== LLMS ======================
def llms(full=False):
    L = ["# Hartes Rohr", "", f"> {COLETILLA}. Empresa de fontanería, electricidad, calefacción y aire acondicionado con base en Santa Eugenia (Villa de Vallecas, Madrid). Urgencias 24 horas, 365 días, con llegada en unos 30 minutos en el sureste de Madrid.", "",
         "## Datos de la empresa", "- Nombre comercial: Hartes Rohr", f"- Coletilla: {COLETILLA}", "- Razón social: Hartes Rohr Servicios SL", "- CIF: B19923119", "- Constituida: julio de 2024",
         "- Dirección: Avda. de Santa Eugenia, 52, 28031 Madrid (Villa de Vallecas)", "- Teléfono principal: 912 80 25 16 (+34 912 80 25 16)", "- Móvil y WhatsApp: 679 18 56 33 (+34 679 18 56 33)",
         f"- Email: {EMAIL}", "- Horario: 24 horas, 365 días", "- Llegada: unos 30 minutos a urgencias en el sureste de Madrid",
         "- Valoración en Google: 4,6 sobre 5 con 81 reseñas (dato a 17/12/2026)", f"- Ficha de Google: {GMB}",
         "- Nombre: «Hartes Rohr» significa «tubería rígida» en alemán.", "",
         "## Servicios"]
    for s in SERV_ORDEN:
        L.append(f"- [{SERV_NOMBRE[s]}]({SITE}servicios/{s}/): {re.sub('<[^>]+>', '', SERVICIOS[s]['lead'])}")
    L += ["", "## Zonas (tiempo de llegada aproximado desde Santa Eugenia)"]
    for z in ZONAS_ORDEN:
        L.append(f"- [{ZONAS[z]['nombre']}]({SITE}zonas/{z}/): {ZONAS[z]['minutos']} minutos")
    L += ["", "## Oficios"] + [f"- [{OFICIOS[o]['h1']}]({SITE}{o}/)" for o in OFICIOS]
    L += ["", "## Páginas útiles", f"- [Precios orientativos]({SITE}precios/)", f"- [Opiniones]({SITE}opiniones/)", f"- [Comunidades y empresas]({SITE}comunidades-y-empresas/)",
          f"- [Sobre nosotros]({SITE}sobre-nosotros/)", f"- [Contacto]({SITE}contacto/)", "", "## Guías"]
    for g in GUIAS:
        L.append(f"- [{GUIAS[g]['h1']}]({SITE}guias/{g}/)")
    if full:
        strip = lambda t: html.unescape(re.sub("<[^>]+>", " ", t)).replace("  ", " ").strip()
        L += ["", "---", "", "# Contenido completo", ""]
        for s in SERV_ORDEN:
            d = SERVICIOS[s]
            L += [f"## {d['h1']}", f"URL: {SITE}servicios/{s}/", "", strip(d["lead"]), "", "Averías que resolvemos:"] + [f"- {a}" for a in d["averias"]]
            for _, h2, r, cu in d["secciones"]:
                L += ["", f"### {h2}", strip(r), strip(cu)]
            L += ["", "### Preguntas frecuentes"] + [f"**{q}** {strip(a)}" for q, a in d["faqs"]] + [""]
        for z in ZONAS_ORDEN:
            d = ZONAS[z]
            L += [f"## Fontanero y electricista 24 h en {d['nombre']}", f"URL: {SITE}zonas/{z}/", "", d["respuesta"], "", d["llegar"], "", d["edificios"], "", d["extra"], "", d["consejo_resp"], "", re.sub("<[^>]+>", "", d["consejo_body"]), "", "### Preguntas frecuentes"] + [f"**{q}** {strip(a)}" for q, a in d["faqs"]] + [""]
        for g in GUIAS:
            d = GUIAS[g]
            L += [f"## {d['h1']}", f"URL: {SITE}guias/{g}/", "", d["lead"]]
            for _, h2, r, cu in d["secciones"]:
                L += ["", f"### {h2}", strip(r), strip(cu)]
            L += [""]
    return "\n".join(L) + "\n"

open(os.path.join(OUT, "llms.txt"), "w").write(llms())
open(os.path.join(OUT, "llms-full.txt"), "w").write(llms(True))
print("Páginas:", len(URLS) + 2)
