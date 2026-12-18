# -*- coding: utf-8 -*-
"""Plantillas compartidas. Cabecera, pie y barra móvil se generan una sola vez."""
import json, os, html
from urllib.parse import quote

SITE = "https://hartesrohr.com/"

# ---- MODO VISTA PREVIA (fase de venta) ----
# True: nadie indexa ni entrena con la web (robots, meta y cabeceras bloquean buscadores e IA).
# Al publicar la web definitiva para el cliente: poner False y regenerar (python3 _generador/build.py .).
PREVIEW = True
FIRMA = "PE-HR-2026-90dd8976"  # huella de autoría: aparece en HTML, CSS y JS para demostrar el origen si se copia
AUTORIA = f"© 2026 Presupuesta Estudios para HARTES ROHR SERVICIOS SL. Diseño, textos y código protegidos. Todos los derechos reservados. Ref. {FIRMA}"
LASTMOD = "2026-12-17"
TEL1, TEL1_HREF = "912 80 25 16", "tel:+34912802516"
TEL2, TEL2_HREF = "679 18 56 33", "tel:+34679185633"
EMAIL = "info@hartesrohr.com"
GMB = "https://www.google.com/maps/search/?api=1&query=Hartes+Rohr+Avda.+de+Santa+Eugenia+52+Madrid"
COLETILLA = "Fontaneros y electricistas 24 h en Madrid"
RATING_HTML = '<!-- ACTUALIZAR VALORACIÓN -->4,6 ★ en Google con 81 reseñas'
GEO = (40.3797, -3.6086)

ZONAS_ORDEN = ["santa-eugenia", "villa-de-vallecas", "puente-de-vallecas", "ensanche-de-vallecas",
               "moratalaz", "vicalvaro", "valdebernardo", "rivas-vaciamadrid", "coslada",
               "san-fernando-de-henares", "arganda-del-rey", "getafe"]
ZONAS_NOMBRE = {"santa-eugenia": "Santa Eugenia", "villa-de-vallecas": "Villa de Vallecas",
                "puente-de-vallecas": "Puente de Vallecas", "ensanche-de-vallecas": "Ensanche de Vallecas",
                "moratalaz": "Moratalaz", "vicalvaro": "Vicálvaro", "valdebernardo": "Valdebernardo",
                "rivas-vaciamadrid": "Rivas-Vaciamadrid", "coslada": "Coslada",
                "san-fernando-de-henares": "San Fernando de Henares", "arganda-del-rey": "Arganda del Rey",
                "getafe": "Getafe"}
SERV_ORDEN = ["fontanero-urgente-madrid", "desatascos-madrid", "fugas-de-agua-madrid",
              "calentadores-termos-calderas-madrid", "calefaccion-radiadores-madrid",
              "electricista-urgente-madrid", "boletin-electrico-madrid",
              "instalacion-aire-acondicionado-madrid", "reparacion-mantenimiento-aire-acondicionado-madrid",
              "reformas-bano-cocina-madrid"]
SERV_NOMBRE = {"fontanero-urgente-madrid": "Fontanero urgente", "desatascos-madrid": "Desatascos",
               "fugas-de-agua-madrid": "Fugas de agua",
               "calentadores-termos-calderas-madrid": "Calentadores, termos y calderas",
               "calefaccion-radiadores-madrid": "Calefacción y radiadores",
               "electricista-urgente-madrid": "Electricista urgente",
               "boletin-electrico-madrid": "Boletín eléctrico",
               "instalacion-aire-acondicionado-madrid": "Instalación de aire acondicionado",
               "reparacion-mantenimiento-aire-acondicionado-madrid": "Reparación y mantenimiento de aire acondicionado",
               "reformas-bano-cocina-madrid": "Reformas de baño y cocina"}

ICON_TEL = '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24"><path fill="currentColor" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>'
ICON_WA = '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.1-.7.3-.2.3-.9.9-.9 2.2s.9 2.5 1 2.7c.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>'


def esc(s):
    return html.escape(s, quote=True)


def wa_url(texto):
    return "https://wa.me/34679185633?text=" + quote(texto)


class Ctx:
    """Contexto de una página: calcula rutas relativas para que funcione abriendo el archivo."""
    def __init__(self, path, absolute=False):
        self.path = path  # "" para inicio, "servicios/x/" para carpetas
        depth = path.count("/")
        self.P = "/" if absolute else ("../" * depth if depth else "")

    def L(self, target):
        """target relativo a la raíz: '' = inicio, 'servicios/' ..."""
        r = self.P + target
        return r if r else "./"


def btn_llamar(cls="btn btn-llamar", texto="Llamar 24 h"):
    return f'<a class="{cls}" href="{TEL1_HREF}" data-evento="llamada">{ICON_TEL}<span>{texto}</span></a>'


def btn_wa(wa, cls="btn btn-wa", texto="WhatsApp"):
    return f'<a class="{cls}" href="{esc(wa_url(wa))}" data-evento="whatsapp" target="_blank" rel="noopener">{ICON_WA}<span>{texto}</span></a>'


def header(c):
    L = c.L
    items = [("#urgencias", "Urgencias 24 h"), ("servicios/", "Servicios"), ("comunidades-y-empresas/", "Empresas y comunidades"),
             ("precios/", "Precios y garantía"), ("zonas/", "Zonas"), ("contacto/", "Contacto")]
    lis = "".join(f'<li><a href="{L(h)}">{t}</a></li>' for h, t in items)
    return f'''<a class="saltar" href="#contenido">Saltar al contenido</a>
<header class="cabecera">
<div class="contenedor cabecera__fila">
<a class="logo" href="{L("")}"><img src="{L("favicon.svg")}" width="40" height="40" alt=""><span class="logo__texto"><strong>Hartes Rohr</strong><small>{COLETILLA}</small></span></a>
<a class="cabecera__tel" href="{TEL1_HREF}" data-evento="llamada">{ICON_TEL}<span><span class="oculto">Llamar 24 horas al </span>{TEL1}</span></a>
<input type="checkbox" id="menu-abrir" class="menu__check" role="switch">
<label for="menu-abrir" class="menu__boton"><span class="menu__icono" aria-hidden="true"></span><span class="menu__texto">Menú</span></label>
<nav class="menu" aria-label="Menú principal"><ul>{lis}</ul></nav>
</div>
</header>'''


def footer(c, wa):
    L = c.L
    serv = "".join(f'<li><a href="{L("servicios/" + s + "/")}">{SERV_NOMBRE[s]}</a></li>' for s in SERV_ORDEN)
    zon = "".join(f'<li><a href="{L("zonas/" + z + "/")}">{ZONAS_NOMBRE[z]}</a></li>' for z in ZONAS_ORDEN)
    return f'''<footer class="pie">
<div class="contenedor pie__rejilla">
<section aria-labelledby="pie-empresa">
<h2 id="pie-empresa" class="pie__titulo">Hartes Rohr</h2>
<p>{COLETILLA}.</p>
<address>Hartes Rohr Servicios SL · CIF B19923119<br>Avda. de Santa Eugenia, 52, 28031 Madrid (Villa de Vallecas)<br>
Teléfono: <a href="{TEL1_HREF}" data-evento="llamada">{TEL1}</a><br>
Móvil y WhatsApp: <a href="{esc(wa_url(wa))}" data-evento="whatsapp" target="_blank" rel="noopener">{TEL2}</a><br>
Email: <a href="mailto:{EMAIL}">{EMAIL}</a></address>
<p>Abierto 24 horas, 365 días.</p>
<p><a href="{GMB}" target="_blank" rel="noopener">{RATING_HTML}</a> <!-- URL DE LA FICHA A CONFIRMAR --></p>
</section>
<nav aria-labelledby="pie-servicios"><h2 id="pie-servicios" class="pie__titulo">Servicios</h2><ul>{serv}</ul></nav>
<nav aria-labelledby="pie-zonas"><h2 id="pie-zonas" class="pie__titulo">Zonas</h2><ul>{zon}</ul></nav>
<nav aria-labelledby="pie-info"><h2 id="pie-info" class="pie__titulo">Información</h2><ul>
<li><a href="{L("precios/")}">Precios orientativos</a></li>
<li><a href="{L("opiniones/")}">Opiniones</a></li>
<li><a href="{L("comunidades-y-empresas/")}">Comunidades y empresas</a></li>
<li><a href="{L("guias/")}">Guías</a></li>
<li><a href="{L("sobre-nosotros/")}">Sobre nosotros</a></li>
<li><a href="{L("contacto/")}">Contacto</a></li>
<li><a href="{L("aviso-legal/")}">Aviso legal</a></li>
<li><a href="{L("politica-de-privacidad/")}">Política de privacidad</a></li>
<li><a href="{L("politica-de-cookies/")}">Política de cookies</a></li>
<li><button type="button" class="enlace-boton" data-cookies="config">Configurar cookies</button></li>
</ul></nav>
</div>
<p class="contenedor pie__legal">2026 © HARTES ROHR SERVICIOS SL · Fontanería, electricidad y aire acondicionado 24 h en Madrid y Comunidad de Madrid.</p>
</footer>
<div class="barra-movil">{btn_llamar("btn btn-llamar")}<a class="btn btn-aviso" href="{L("contacto/")}#formulario" data-evento="formulario">Solicitar aviso</a></div>
<div id="aviso-cookies" class="cookies" role="region" aria-label="Aviso de cookies" hidden>
<p>Usamos cookies de analítica solo si nos das permiso, para saber qué páginas ayudan más. <a href="{L("politica-de-cookies/")}">Más información</a>.</p>
<div class="cookies__botones"><button type="button" class="btn btn-claro" data-cookies="no">Rechazar</button><button type="button" class="btn btn-claro" data-cookies="si">Aceptar</button></div>
</div>
<script src="{L("js/cookies.js")}" defer></script>
<script src="{L("js/main.js")}" defer></script>'''


# ---------------- Schema ----------------
def org_graph():
    return [
        {"@type": "Organization", "@id": SITE + "#organizacion", "name": "Hartes Rohr",
         "legalName": "Hartes Rohr Servicios SL", "taxID": "B19923119", "url": SITE,
         "logo": SITE + "favicon.svg", "email": EMAIL, "telephone": "+34912802516",
         "foundingDate": "2024-07", "slogan": COLETILLA},
        {"@type": "WebSite", "@id": SITE + "#web", "name": "Hartes Rohr", "url": SITE, "inLanguage": "es-ES",
         "publisher": {"@id": SITE + "#organizacion"}},
        local_business(),
    ]


def local_business():
    return {
        "@type": ["Plumber", "Electrician", "HVACBusiness"], "@id": SITE + "#negocio",
        "name": "Hartes Rohr", "legalName": "Hartes Rohr Servicios SL", "taxID": "B19923119",
        "description": "Fontaneros y electricistas 24 h en Madrid y la Comunidad de Madrid. Fontanería, desatascos, electricidad, boletines, calefacción y aire acondicionado para particulares, comunidades y empresas, con llegada en unos 30 minutos a urgencias en el sureste de Madrid.",
        "slogan": COLETILLA, "url": SITE, "telephone": "+34912802516", "email": EMAIL,
        "image": SITE + "img/og.jpg", "logo": SITE + "favicon.svg", "priceRange": "€€",
        "address": {"@type": "PostalAddress", "streetAddress": "Avda. de Santa Eugenia, 52",
                    "postalCode": "28031", "addressLocality": "Madrid", "addressRegion": "Madrid",
                    "addressCountry": "ES"},
        "geo": {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]},
        "contactPoint": [{"@type": "ContactPoint", "telephone": "+34912802516", "contactType": "customer service", "areaServed": "ES", "availableLanguage": "es", "hoursAvailable": "Mo-Su 00:00-23:59"},
                         {"@type": "ContactPoint", "telephone": "+34679185633", "contactType": "emergency", "areaServed": "ES", "availableLanguage": "es"}],
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
                                       "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
                                       "opens": "00:00", "closes": "23:59"}],
        "areaServed": [{"@type": "Place", "name": ZONAS_NOMBRE[z] + (", Madrid" if z not in ("rivas-vaciamadrid", "coslada", "san-fernando-de-henares", "arganda-del-rey", "getafe") else "")} for z in ZONAS_ORDEN] + [{"@type": "City", "name": "Madrid"}, {"@type": "AdministrativeArea", "name": "Comunidad de Madrid"}],
        "sameAs": [GMB],
        "aggregateRating": {"@type": "AggregateRating", "ratingValue": "4.6", "reviewCount": "81", "bestRating": "5", "worstRating": "1"},
        "parentOrganization": {"@id": SITE + "#organizacion"},
    }


def breadcrumb_schema(crumbs):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate(crumbs)]}


def faq_schema(faqs):
    import re
    def plain(t):
        return html.unescape(re.sub(r"<[^>]+>", "", t))
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in faqs]}


def service_schema(nombre, slug, desc, zonas=None):
    zs = zonas or ZONAS_ORDEN
    return {"@type": "Service", "@id": SITE + slug + "#servicio", "name": nombre, "serviceType": nombre,
            "description": desc, "provider": {"@id": SITE + "#negocio"},
            "areaServed": [{"@type": "Place", "name": ZONAS_NOMBRE[z]} for z in zs],
            "url": SITE + slug, "availableChannel": {"@type": "ServiceChannel", "servicePhone": {"@type": "ContactPoint", "telephone": "+34912802516"}}}


# ---------------- Bloques ----------------
def breadcrumbs_html(c, crumbs):
    out = []
    for i, (n, p) in enumerate(crumbs):
        if i == len(crumbs) - 1:
            out.append(f'<li aria-current="page">{esc(n)}</li>')
        else:
            out.append(f'<li><a href="{c.L(p)}">{esc(n)}</a></li>')
    return f'<nav class="migas contenedor" aria-label="Migas de pan"><ol>{"".join(out)}</ol></nav>'


def confianza():
    return f'''<ul class="confianza" aria-label="Por qué llamarnos">
<li><a href="{GMB}" target="_blank" rel="noopener"><strong>{RATING_HTML}</strong></a></li>
<li><strong>24 h</strong> los 365 días</li>
<li>Llegada en <strong>unos 30 minutos</strong> a urgencias en el sureste de Madrid</li>
<li><strong>Presupuesto sin compromiso</strong> antes de empezar</li>
</ul>'''


def botones(wa):
    return f'<div class="botones">{btn_llamar("btn btn-llamar btn-grande", "Llamar 24 h · " + TEL1)}{btn_wa(wa, "btn btn-wa btn-grande", "Escribir por WhatsApp")}</div>'


def cta(c, wa, titulo="¿Tienes una avería ahora mismo?", texto=None):
    texto = texto or "Llámanos o escríbenos por WhatsApp. Te decimos al momento cuándo llegamos y te damos el presupuesto antes de empezar."
    return f'''<section class="cta" aria-labelledby="cta-titulo">
<div class="contenedor">
<h2 id="cta-titulo">{titulo}</h2>
<p>{texto}</p>
{botones(wa)}
<p class="cta__extra">¿No es urgente? <a href="{c.L("contacto/")}">Pide presupuesto con el formulario</a> y te respondemos.</p>
</div>
</section>'''


_N = [0]


def _variante(clase):
    _N[0] += 1
    return clase + (" seccion--tinte" if _N[0] % 2 == 0 else "")


def oculta(seccion_html, motivo):
    """Oculta una sección cuyo contenido aún no es real, sin romper la alternancia de fondos."""
    _N[0] -= 1
    return f"<!-- [DATO REAL PENDIENTE] {motivo}: rellenar y quitar «hidden». -->\n" + seccion_html.replace("<section ", "<section hidden ", 1)


def faqs_html(faqs, titulo="Preguntas frecuentes", intro=None, hid="faq"):
    items = "".join(f'<details class="faq"><summary>{q}</summary><div class="faq__resp"><p>{a}</p></div></details>' for q, a in faqs)
    intro_html = f'<p class="respuesta">{intro}</p>' if intro else ""
    return f'<section class="{_variante("seccion seccion--faq")}" aria-labelledby="{hid}"><div class="contenedor estrecho"><div class="seccion__cabeza"><h2 id="{hid}">{titulo}</h2>{intro_html}</div><div class="seccion__cuerpo faqs">{items}</div></div></section>'


def foto(texto, alt):
    return f'''<!-- [DATO REAL PENDIENTE] Foto oculta: sustituir por la imagen real y quitar «hidden». -->
<figure class="foto-pendiente" hidden>
<div class="foto-pendiente__caja" role="img" aria-label="{esc(alt)}">[FOTO REAL: {esc(texto)}]</div>
<!-- Sustituir por (RUTA = ../ o ../../ según la carpeta): <picture><source srcset="RUTA/img/NOMBRE.avif" type="image/avif"><img src="RUTA/img/NOMBRE.webp" width="800" height="600" alt="{esc(alt)}" loading="lazy" decoding="async"></picture> -->
<figcaption>{esc(alt)}</figcaption>
</figure>'''


def resenas(n=6, zona=None):
    cards = "".join(f'''<article class="resena">
<p class="resena__marcador">[RESEÑA REAL DE GOOGLE: nombre, estrellas, texto, fecha{(" — cliente de " + zona) if zona else ""}]</p>
</article>''' for _ in range(n))
    return f'<!-- [DATO REAL PENDIENTE] Reseñas ocultas: pegar las reseñas reales y quitar «hidden». -->\n<div class="resenas" hidden>{cards}</div><p class="resenas__fuente">Reseñas verificadas de Google. <a href="{GMB}" target="_blank" rel="noopener">Ver todas en la ficha de Google</a> ({RATING_HTML}). <!-- URL DE LA FICHA A CONFIRMAR --></p>'


def tarjetas_servicios(c, slugs=None, textos=None):
    slugs = slugs or SERV_ORDEN
    out = []
    for s in slugs:
        t = (textos or {}).get(s, "")
        p = f"<p>{t}</p>" if t else ""
        out.append(f'<li class="tarjeta"><h3><a href="{c.L("servicios/" + s + "/")}">{SERV_NOMBRE[s]}</a></h3>{p}<span class="tarjeta__flecha" aria-hidden="true">→</span></li>')
    return f'<ul class="tarjetas">{"".join(out)}</ul>'


def lista_zonas(c, slugs=None):
    slugs = slugs or ZONAS_ORDEN
    return '<ul class="chips">' + "".join(f'<li><a href="{c.L("zonas/" + z + "/")}">{ZONAS_NOMBRE[z]}</a></li>' for z in slugs) + "</ul>"


def seccion(hid, titulo, respuesta, cuerpo="", clase="seccion"):
    clase = _variante(clase)
    resp = f'<p class="respuesta">{respuesta}</p>' if respuesta else ""
    cuerpo_html = f'<div class="seccion__cuerpo">{cuerpo}</div>' if cuerpo else ""
    return f'<section class="{clase}" aria-labelledby="{hid}"><div class="contenedor estrecho"><div class="seccion__cabeza"><h2 id="{hid}">{titulo}</h2>{resp}</div>{cuerpo_html}</div></section>'


# ---------------- Página ----------------
def page(c, *, title, desc, h1, body, crumbs=None, schema_extra=None, wa="Hola, necesito un fontanero o electricista urgente en Madrid",
         hero_lead=None, hero_extra="", noindex=False, og_type="website", out_root=None):
    assert len(title) <= 60, (title, len(title))
    assert len(desc) <= 155, (desc, len(desc))
    canon = SITE + c.path
    graph = org_graph()
    if crumbs:
        graph.append(breadcrumb_schema(crumbs))
    graph.append({"@type": "WebPage", "@id": canon + "#pagina", "url": canon, "name": title, "description": desc,
                  "inLanguage": "es-ES", "isPartOf": {"@id": SITE + "#web"}, "about": {"@id": SITE + "#negocio"},
                  "dateModified": LASTMOD})
    graph += (schema_extra or [])
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
    robots = '<meta name="robots" content="noindex, follow">' if noindex else '<meta name="robots" content="index, follow, max-image-preview:large">'
    if PREVIEW:
        robots = '<meta name="robots" content="noindex, nofollow, noarchive, nosnippet, noimageindex, noai, noimageai">\n<meta name="tdm-reservation" content="1">'
    L = c.L
    migas = breadcrumbs_html(c, crumbs) if crumbs and len(crumbs) > 1 else ""
    lead = f'<p class="hero__lead respuesta">{hero_lead}</p>' if hero_lead else ""
    _N[0] = 0
    doc = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<!-- {AUTORIA} -->
<meta name="author" content="Presupuesta Estudios">
<meta name="copyright" content="{AUTORIA}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{robots}
<link rel="canonical" href="{canon}">
<link rel="icon" href="{L("favicon.svg")}" type="image/svg+xml">
<link rel="manifest" href="{L("site.webmanifest")}">
<meta name="theme-color" content="#f6f6f3">
<link rel="preload" href="{L("fonts/schibsted-grotesk-800.woff2")}" as="font" type="font/woff2" crossorigin>
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="es_ES">
<meta property="og:site_name" content="Hartes Rohr">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{SITE}img/og.jpg">
<link rel="stylesheet" href="{L("css/styles.css")}">
<!-- ANALÍTICA: escribe aquí tu ID de Google Analytics 4 (G-XXXXXXXXXX). js/cookies.js solo la carga
     si el visitante pulsa "Aceptar" en el aviso de cookies. Vacío = no se carga nada. -->
<meta name="ga-id" content="">
<!-- ACTUALIZAR VALORACIÓN (aggregateRating en el JSON-LD) -->
<script type="application/ld+json">{ld}</script>
</head>
<body>
{header(c)}
{migas}
<main id="contenido">
<section class="hero">
<div class="contenedor">
<h1>{h1.replace("24 h", "24&nbsp;h")}</h1>
{lead}
{hero_extra}
</div>
<!-- [DATO REAL PENDIENTE] Foto a sangre del hero. Cuando haya foto real, pegar aquí:
<figure class="hero__foto"><picture><source srcset="RUTA/img/hero.avif" type="image/avif"><img src="RUTA/img/hero.webp" width="1600" height="900" alt="Descripción real de la foto" fetchpriority="high" decoding="async"></picture></figure> -->
</section>
{body}
</main>
{footer(c, wa)}
</body>
</html>
'''
    return doc


def write(root, c, doc, filename="index.html"):
    d = os.path.join(root, c.path) if c.path and c.path.endswith("/") else root
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, filename), "w", encoding="utf-8") as f:
        f.write(doc)
