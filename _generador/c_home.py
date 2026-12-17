# -*- coding: utf-8 -*-
"""Home: dirección «precisión industrial». Diez bloques numerados con layouts distintos."""
from base import *

DP = "[DATO REAL PENDIENTE]"

ZONAS_RESTO = ["Madrid Centro", "Salamanca", "Chamberí", "Retiro", "Tetuán", "Arganzuela", "Usera",
               "Pozuelo de Alarcón", "Alcobendas", "Leganés", "Móstoles", "Alcalá de Henares", "Fuenlabrada", "Torrejón de Ardoz"]

HERO_LEAD = ("Fugas, atascos, apagones y aire acondicionado en Madrid, a cualquier hora. Desde Santa Eugenia llegamos en unos "
             "30 minutos a las urgencias del sureste; en el resto de la Comunidad de Madrid te damos la hora exacta al llamar. "
             "Precio cerrado antes de tocar nada: sin cruzar los dedos.")

FAQ = [
    ("¿Atendéis urgencias de fontanería y electricidad las 24 horas?",
     "Sí. Atendemos urgencias de fontanería, electricidad y aire acondicionado las 24 horas, los 365 días, en el 912 80 25 16. Al llamar te decimos cuándo llegamos y qué tienes que hacer mientras tanto, como cortar el agua o bajar el interruptor general."),
    ("¿Cuánto tardáis en llegar a una urgencia en Madrid?",
     "En el sureste de Madrid (Vallecas, Moratalaz, Vicálvaro, Rivas, Coslada y alrededores) llegamos en unos 30 minutos desde nuestra base en Santa Eugenia. En el resto de Madrid capital y de la Comunidad te damos una hora concreta al llamar, según el tráfico y el técnico disponible."),
    ("¿Me dais el precio antes de empezar la reparación?",
     "Sí. El técnico revisa la avería, te explica qué hay que hacer y te da un precio cerrado. Solo empezamos cuando lo aceptas. Si al abrir aparece algo distinto, paramos y te damos un precio nuevo antes de seguir. Así no hay sorpresas en la factura."),
    ("¿Cuándo es obligatorio el boletín eléctrico?",
     "El boletín eléctrico, o certificado de instalación eléctrica (CIE), te lo pide la distribuidora para dar de alta la luz, cuando la instalación lleva tiempo sin suministro, al subir la potencia por encima de lo que admite tu instalación y en algunos cambios de titular. Lo emite una empresa instaladora habilitada."),
    ("¿Cada cuánto hay que revisar el aire acondicionado?",
     "En una vivienda, lo recomendable es una revisión profesional al año, mejor en primavera, y limpiar los filtros cada dos a cuatro semanas en temporada. En oficinas y locales con equipos grandes, el reglamento de instalaciones térmicas (RITE) y la normativa de gases fluorados pueden exigir revisiones periódicas."),
    ("¿Trabajáis para comunidades de vecinos, administradores y empresas?",
     "Sí. Atendemos averías en zonas comunes, bajantes, garajes, locales y oficinas, con factura a nombre de la comunidad o la empresa e informe con fotos del trabajo. También ofrecemos mantenimiento preventivo de fontanería, electricidad y climatización con un único interlocutor."),
    ("¿Qué significa Hartes Rohr?",
     "«Hartes Rohr» significa «tubería rígida» en alemán. Elegimos el nombre por lo que representa: rigor, solidez y trabajo bien hecho. Como no es fácil de recordar, siempre lo acompañamos de lo que hacemos: fontaneros y electricistas 24 h en Madrid."),
]


def etiqueta(n, texto, oscuro=False):
    return f'<p class="etiqueta{" etiqueta--clara" if oscuro else ""}"><span>{n} —</span> {texto}</p>'


def hero_extra(c):
    L = c.L
    tri = [
        (TEL1_HREF, "A", "Urgencia ahora", "Fuga, apagón, sin agua caliente o sin aire. Llama y salimos.", 'data-evento="llamada"'),
        ("#asistente", "B", "Reparación programada", "Algo falla pero puede esperar. Te damos cita con franja cerrada.", ""),
        (L("servicios/instalacion-aire-acondicionado-madrid/"), "C", "Instalación", "Aire acondicionado, termo, cuadro o puntos de luz nuevos.", ""),
        (L("comunidades-y-empresas/"), "D", "Boletín o mantenimiento", "Certificados, revisiones y contratos para comunidades y empresas.", ""),
    ]
    items = "".join(f'<li><a href="{h}" {ev}><span class="triaje__letra">{l}</span><span class="triaje__texto"><strong>{t}</strong><span>{d}</span></span><span class="triaje__flecha" aria-hidden="true">→</span></a></li>' for h, l, t, d, ev in tri)
    return f'''<div class="hero__accion">
<p class="estado"><span class="estado__punto" aria-hidden="true"></span>24 h activo · 365 días</p>
<a class="tel-gigante" href="{TEL1_HREF}" data-evento="llamada"><span class="tel-gigante__etiqueta">Urgencias 24 h · Llamar</span><span class="tel-gigante__num">{TEL1}</span></a>
<p class="hero__prueba"><a href="{GMB}" target="_blank" rel="noopener">{RATING_HTML}</a> · <a href="{TEL2_HREF}" data-evento="llamada">Móvil {TEL2}</a></p>
</div>
<nav class="triaje" aria-labelledby="triaje-t"><p class="etiqueta" id="triaje-t"><span>¿Qué</span> necesitas?</p><ol>{items}</ol></nav>'''


def body(c):
    L = c.L
    out = []

    # 02 — Banda de urgencias (antracita)
    pasos_urg = [
        ("Agua", "Cierra la llave de paso general (cocina, baño o armario de contadores). Si el agua llega a enchufes, baja también el interruptor general."),
        ("Luz", "Si salta el diferencial, baja todos los automáticos, sube el diferencial y ve subiendo uno a uno. Si huele a quemado, no toques nada."),
        ("Aire y calefacción", "Apaga el equipo desde el mando y desde el cuadro. Si gotea, pon un recipiente. Si huele a gas, sal de casa y llama al 112."),
    ]
    cols = "".join(f'<li><h3><span class="mono">{i+1:02d}</span> {t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(pasos_urg))
    out.append(f'''<section class="banda banda--oscura" id="urgencias" aria-labelledby="urg-t"><div class="contenedor">
{etiqueta("02", "Urgencias 24 h", True)}
<div class="banda__cabeza"><h2 id="urg-t">¿Urgencia ahora? Esto es lo que tienes que hacer mientras llegamos</h2>
<p class="respuesta">Lo primero es cortar el daño: el agua desde la llave de paso general y la luz desde el interruptor general del cuadro. No manipules tuberías ni cables con tensión. Después llama al 912 80 25 16: te decimos por teléfono qué comprobar y a qué hora llega el técnico.</p></div>
<ol class="urgencias">{cols}</ol>
<a class="tel-banda" href="{TEL1_HREF}" data-evento="llamada"><span>Llamar ahora 24 h</span><span class="mono">{TEL1}</span></a>
</div></section>''')

    # 03 — Catálogo de los tres oficios
    oficios = [
        ("fontaneria/", "Fontanería 24 h", [
            ("servicios/fugas-de-agua-madrid/", "Fugas de agua y tuberías rotas"),
            ("servicios/desatascos-madrid/", "Desatascos de fregaderos, lavabos y bajantes"),
            ("servicios/fontanero-urgente-madrid/", "Grifos, sanitarios y duchas"),
            ("servicios/fugas-de-agua-madrid/", "Cambio de tuberías y acometidas"),
            ("servicios/calentadores-termos-calderas-madrid/", "Termos eléctricos y calentadores"),
            ("servicios/reformas-bano-cocina-madrid/", "Fontanería para reformas de baño y cocina"),
            ("comunidades-y-empresas/", "Mantenimiento para comunidades y empresas")]),
        ("electricidad/", "Electricidad", [
            ("servicios/electricista-urgente-madrid/", "Cortocircuitos, apagones y averías"),
            ("servicios/electricista-urgente-madrid/", "Cuadros eléctricos y diferenciales"),
            ("electricidad/", "Instalaciones en viviendas, oficinas y locales"),
            ("electricidad/", "Iluminación LED y eficiencia energética"),
            ("electricidad/", "Protección contra sobretensiones"),
            ("servicios/boletin-electrico-madrid/", "Boletines y certificados de instalación"),
            ("comunidades-y-empresas/", "Mantenimiento para comunidades y empresas")]),
        ("aire-acondicionado/", "Aire acondicionado y climatización", [
            ("servicios/instalacion-aire-acondicionado-madrid/", "Instalación de splits y multisplits"),
            ("servicios/instalacion-aire-acondicionado-madrid/", "Equipos por conductos e industriales"),
            ("servicios/reparacion-mantenimiento-aire-acondicionado-madrid/", "Diagnóstico y reparación de averías"),
            ("servicios/reparacion-mantenimiento-aire-acondicionado-madrid/", "Fugas y recarga de gas refrigerante"),
            ("servicios/reparacion-mantenimiento-aire-acondicionado-madrid/", "Mantenimiento preventivo y limpieza de filtros"),
            ("servicios/calefaccion-radiadores-madrid/", "Calefacción y radiadores"),
            ("comunidades-y-empresas/", "Climatización para oficinas y locales")]),
    ]
    cols = ""
    for i, (href, t, subs) in enumerate(oficios):
        lis = "".join(f'<li><a href="{L(h)}">{s}</a></li>' for h, s in subs)
        cols += f'<article class="oficio"><p class="oficio__num mono">0{i+1}</p><h3><a href="{L(href)}">{t}</a></h3><ul>{lis}</ul><a class="oficio__mas" href="{L(href)}">Ver {t.split(" ")[0].lower()} <span aria-hidden="true">→</span></a></article>'
    out.append(f'''<section class="banda" aria-labelledby="ofi-t"><div class="contenedor">
{etiqueta("03", "Servicios")}
<div class="banda__cabeza"><h2 id="ofi-t">Tres oficios, una sola empresa que responde</h2>
<p class="respuesta">Hacemos fontanería, electricidad y climatización con técnicos propios. Una fuga que moja un cuadro eléctrico o un aire acondicionado que necesita línea nueva se resuelven en la misma visita, con un único presupuesto. Atendemos a particulares, locales, oficinas y comunidades de vecinos.</p></div>
<div class="catalogo">{cols}</div>
</div></section>''')

    # 04 — Asistente rápido de avería
    opt = lambda pares: "".join(f'<option value="{v}">{t}</option>' for v, t in pares)
    out.append(f'''<section class="banda banda--tinte" id="asistente" aria-labelledby="asi-t"><div class="contenedor">
{etiqueta("04", "Asistente rápido de avería")}
<div class="banda__cabeza"><h2 id="asi-t">Dinos qué pasa y te decimos cómo lo atendemos</h2>
<p class="respuesta">Elige el oficio, si es urgente, quién eres y dónde estás. Te decimos qué tener a mano, cómo priorizamos tu aviso y el siguiente paso: llamar ahora o enviarnos el formulario ya rellenado. Tarda diez segundos y no guarda ningún dato.</p></div>
<div class="asistente">
<form class="asistente__form" action="{L("contacto/")}" method="get" data-asistente>
<div class="campo"><label for="a-esp">Oficio</label><select id="a-esp" name="servicio">{opt([("fontaneria", "Fontanería"), ("electricidad", "Electricidad"), ("clima", "Aire acondicionado o calefacción")])}</select></div>
<fieldset class="campo"><legend>¿Es urgente?</legend><label class="radio"><input type="radio" name="urgente" value="si" checked> Sí, ahora</label><label class="radio"><input type="radio" name="urgente" value="no"> Puede esperar</label></fieldset>
<div class="campo"><label for="a-cli">Tipo de cliente</label><select id="a-cli" name="cliente">{opt([("particular", "Particular"), ("comunidad", "Comunidad de vecinos o administrador"), ("empresa", "Local, oficina o empresa")])}</select></div>
<div class="campo"><label for="a-zona">Zona</label><select id="a-zona" name="zona">{opt([("sureste", "Sureste de Madrid (Vallecas, Moratalaz, Vicálvaro, Rivas, Coslada…)"), ("madrid", "Resto de Madrid capital"), ("comunidad", "Otro municipio de la Comunidad de Madrid")])}</select></div>
<button class="btn btn-claro" type="submit">Continuar al formulario</button>
</form>
<div class="asistente__resultado" aria-live="polite" data-resultado>
<p class="etiqueta"><span>Resultado</span></p>
<p>Elige las opciones y verás aquí qué tener a mano y cómo atendemos tu aviso. Si tienes una urgencia, no esperes: <a href="{TEL1_HREF}" data-evento="llamada">llama al {TEL1}</a>.</p>
</div>
</div>
</div></section>''')

    # 05 — Proceso en 4 pasos
    pasos = [("Nos cuentas el problema", "Por teléfono o formulario. Si puedes, con una foto. Te decimos cuándo llegamos."),
             ("Diagnóstico y precio previo", "El técnico localiza la avería y te da un precio cerrado. Sin tu visto bueno, no empezamos."),
             ("Intervenimos", "Reparamos con material habitual en furgoneta, protegemos la zona y probamos que funciona."),
             ("Parte y garantía", f"Te entregamos factura y parte del trabajo. Garantía por escrito: {DP}.")]
    lis = "".join(f'<li><span class="proceso__num mono">{i+1:02d}</span><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(pasos))
    out.append(f'''<section class="banda" aria-labelledby="pro-t"><div class="contenedor">
{etiqueta("05", "Cómo trabajamos")}
<div class="banda__cabeza"><h2 id="pro-t">Cuatro pasos, siempre en el mismo orden</h2>
<p class="respuesta">Nos cuentas el problema, diagnosticamos y te damos el precio, intervenimos y te entregamos el parte con la garantía. El precio se acuerda antes de empezar, nunca después. Si la reparación cambia al abrir, paramos y te lo consultamos.</p></div>
<ol class="proceso">{lis}</ol>
</div></section>''')

    # 06 — Contrato en 5 puntos
    puntos = [("Respuesta", "Atendemos el teléfono 24 h. En urgencias del sureste de Madrid llegamos en unos 30 minutos; en el resto, te damos hora concreta y te avisamos si cambia."),
              ("Presupuesto previo", "Precio cerrado antes de intervenir. Si aparece algo distinto, paramos y te damos un precio nuevo por escrito."),
              ("Cumplimiento normativo", f"Trabajos según el Reglamento Electrotécnico de Baja Tensión y el RITE. Empresa instaladora: {DP}. Seguro de responsabilidad civil: {DP}."),
              ("Limpieza y entrega", "Protegemos suelos y muebles, retiramos el material sobrante y probamos contigo que todo funciona antes de irnos."),
              ("Garantía", f"Garantía por escrito en mano de obra y material: {DP}. Si algo falla por nuestro trabajo, volvemos sin coste.")]
    lis = "".join(f'<li><span class="mono">{i+1:02d}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for i, (t, d) in enumerate(puntos))
    out.append(f'''<section class="banda banda--tinte" aria-labelledby="con-t"><div class="contenedor contrato">
<div class="contrato__cabeza">{etiqueta("06", "Compromisos")}
<h2 id="con-t">Nuestro contrato en 5 puntos</h2>
<p class="respuesta">Son compromisos concretos, no adjetivos: cuándo respondemos, cuándo sabes el precio, qué normas cumplimos, cómo dejamos la casa y qué garantía te damos. Los datos que aún faltan los publicaremos en cuanto estén verificados, nunca antes.</p></div>
<ol class="contrato__lista">{lis}</ol>
</div></section>''')

    # 07 — Cómo calculamos el precio
    filas = [("Desplazamiento", "Ir a tu domicilio dentro de nuestra zona", DP),
             ("Diagnóstico", "Localizar la avería y explicarte la solución", DP),
             ("Mano de obra", "Tiempo real de trabajo del técnico", f"{DP} / hora"),
             ("Material", "Piezas y material empleado, a precio de mercado", "Según trabajo"),
             ("Suplemento nocturno o festivo", f"Avisos en horario nocturno ({DP}), fines de semana y festivos", DP)]
    trs = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td class="mono">{p}</td></tr>' for a, b, p in filas)
    out.append(f'''<section class="banda" aria-labelledby="pre-t"><div class="contenedor">
{etiqueta("07", "Precios y garantía")}
<div class="banda__cabeza"><h2 id="pre-t">Cómo calculamos el precio</h2>
<p class="respuesta">Cada factura suma cinco conceptos: desplazamiento, diagnóstico, mano de obra, material y, solo si aplica, el suplemento nocturno o festivo. Te damos el total cerrado antes de empezar. Los importes exactos los publicaremos cuando estén confirmados.</p></div>
<table class="tabla tabla--ancha"><thead><tr><th scope="col">Concepto</th><th scope="col">Qué incluye</th><th scope="col">Importe</th></tr></thead><tbody>{trs}</tbody></table>
<p><a class="enlace-flecha" href="{L("precios/")}">Ver precios orientativos por servicio <span aria-hidden="true">→</span></a></p>
</div></section>''')

    # 08 — Particulares vs comunidades y empresas (split)
    out.append(f'''<section class="split" aria-labelledby="seg-t"><h2 id="seg-t" class="oculto">Para particulares y para comunidades y empresas</h2>
<div class="split__mitad"><div class="split__interior">
{etiqueta("08", "Particulares")}
<h3>Tu casa, a cualquier hora</h3>
<p>Urgencias 24 h, reparaciones programadas con franja cerrada, instalaciones de aire acondicionado y reformas de baño y cocina. Precio antes de empezar y factura del trabajo.</p>
<ul class="lista-linea"><li>Llamada directa con un técnico</li><li>Hora de llegada concreta</li><li>Presupuesto cerrado antes de intervenir</li></ul>
{btn_llamar("btn btn-llamar", "Llamar 24 h")}
</div></div>
<div class="split__mitad split__mitad--oscura"><div class="split__interior">
{etiqueta("08", "Comunidades, administradores y empresas", True)}
<h3>Un único interlocutor para todo el edificio o negocio</h3>
<p>Mantenimiento preventivo de fontanería, electricidad y climatización para comunidades de vecinos, administradores de fincas, comercios, oficinas y naves.</p>
<ul class="lista-linea"><li>Partes con foto e informe de cada intervención {DP}</li><li>Boletines y certificados de instalación</li><li>Facturación centralizada a la comunidad o empresa</li><li>Prioridad en urgencias y trabajos fuera de horario</li></ul>
<a class="btn btn-claro-oscuro" href="{L("comunidades-y-empresas/")}">Pedir propuesta de mantenimiento</a>
</div></div>
</section>''')

    # 09 — Normativa + zonas
    norma = [("¿Cuándo es obligatorio el boletín eléctrico (CIE)?", "Para dar de alta la luz en una vivienda o local, cuando la instalación lleva tiempo sin suministro, al subir la potencia por encima de lo que admite el certificado anterior y en algunos cambios de titular. Lo emite y registra una empresa instaladora habilitada en la Comunidad de Madrid."),
             ("¿Qué obliga el RITE en climatización?", "El Reglamento de Instalaciones Térmicas en los Edificios fija el mantenimiento periódico de calefacción y climatización según la potencia instalada. En viviendas con equipos pequeños basta una revisión anual recomendada; en oficinas y locales con potencias mayores, las revisiones son obligatorias y deben documentarse."),
             ("¿Quién puede manipular el gas refrigerante?", "Solo personal con certificado de manipulación de gases fluorados. Recargar gas sin localizar y reparar la fuga está desaconsejado: el equipo vuelve a perderlo. En equipos con cierta carga de refrigerante, la normativa exige controles de fugas periódicos."),
             ("¿Qué debe tener un cuadro eléctrico de vivienda?", "Un interruptor general, al menos un diferencial y un magnetotérmico por circuito (alumbrado, enchufes, cocina, lavadora, baño). Si tu cuadro aún tiene fusibles o no tiene diferencial, no cumple el reglamento actual y conviene renovarlo.")]
    dets = "".join(f'<details class="faq"><summary>{q}</summary><div class="faq__resp"><p>{a}</p></div></details>' for q, a in norma)
    cerca = "".join(f'<li><a href="{L("zonas/" + z + "/")}">{ZONAS_NOMBRE[z]}</a><span class="mono">30 min</span></li>' for z in ZONAS_ORDEN)
    resto = "".join(f"<li>{z}</li>" for z in ZONAS_RESTO)
    out.append(f'''<section class="banda banda--tinte" aria-labelledby="nor-t"><div class="contenedor norma">
<div>{etiqueta("09", "Normativa en corto")}
<h2 id="nor-t">Lo que dice la norma, explicado en dos minutos</h2>
<p class="respuesta">Boletín eléctrico, mantenimiento de climatización y gases refrigerantes tienen reglas claras. Te las resumimos para que sepas qué es obligatorio y qué es recomendable antes de pedir presupuesto, y para que nadie te venda un trámite que no necesitas.</p>
<div class="faqs">{dets}</div></div>
<div id="zonas-home"><h2 class="h2-peq">Zonas de servicio</h2>
<p class="respuesta">Cubrimos Madrid capital y la Comunidad de Madrid desde Santa Eugenia. En el sureste llegamos en unos 30 minutos a las urgencias; en el resto te damos la hora exacta al llamar.</p>
<h3 class="mono-titulo">Llegada en unos 30 min</h3><ul class="zonas-lista">{cerca}</ul>
<h3 class="mono-titulo">Resto de Madrid y Comunidad · hora al llamar</h3><ul class="zonas-resto">{resto}</ul>
<p><a class="enlace-flecha" href="{L("zonas/")}">Mapa de cobertura <span aria-hidden="true">→</span></a></p></div>
</div></section>''')

    # 10 — FAQ + cierre con «Solicitar aviso»
    dets = "".join(f'<details class="faq"><summary>{q}</summary><div class="faq__resp"><p>{a}</p></div></details>' for q, a in FAQ)
    out.append(f'''<section class="banda" aria-labelledby="faq-t"><div class="contenedor faq-home">
<div>{etiqueta("10", "Preguntas frecuentes")}
<h2 id="faq-t">Respuestas directas antes de llamar</h2>
<p class="respuesta">Estas son las dudas que más nos plantean antes de pedir un servicio: tiempos, precio, boletín, mantenimiento y para quién trabajamos. Si la tuya no está aquí, llámanos al 912 80 25 16 a cualquier hora y te respondemos al momento.</p></div>
<div class="faqs">{dets}</div>
</div></section>''')

    out.append(f'''<section class="cierre" id="aviso" aria-labelledby="cie-t"><div class="contenedor cierre__rejilla">
<div>{etiqueta("—", "Solicitar aviso", True)}
<h2 id="cie-t">Te llamamos nosotros</h2>
<p>Déjanos tu teléfono y te llamamos para darte precio y hora. Si es una urgencia, no esperes: llama ahora.</p>
<a class="tel-banda" href="{TEL1_HREF}" data-evento="llamada"><span>Urgencias 24 h</span><span class="mono">{TEL1}</span></a>
<address class="cierre__datos">HARTES ROHR SERVICIOS SL · Avda. de Santa Eugenia, 52, 28031 Madrid<br><a href="{TEL2_HREF}" data-evento="llamada">{TEL2}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></address>
</div>
<!-- FORMULARIO: Netlify Forms. Para Formspree, quita data-netlify y netlify-honeypot y usa action="https://formspree.io/f/TU_ID". -->
<form class="formulario formulario--oscuro" name="aviso" method="POST" action="/contacto/gracias/" data-netlify="true" netlify-honeypot="bot-field" data-evento="formulario">
<input type="hidden" name="form-name" value="aviso">
<p class="oculto"><label>No rellenes este campo: <input name="bot-field"></label></p>
<div class="campo"><label for="av-nombre">Nombre</label><input id="av-nombre" name="nombre" type="text" autocomplete="name" required maxlength="80"></div>
<div class="campo"><label for="av-tel">Teléfono</label><input id="av-tel" name="telefono" type="tel" autocomplete="tel" inputmode="tel" required pattern="(\\+34|0034)?[ ]?[6789][0-9 ]{{8,11}}" title="Teléfono español de 9 cifras"></div>
<div class="campo"><label for="av-cp">Código postal</label><input id="av-cp" name="codigo_postal" type="text" inputmode="numeric" autocomplete="postal-code" required pattern="(28|19|45)[0-9]{{3}}" maxlength="5" title="Código postal de 5 cifras"></div>
<div class="campo"><label for="av-que">¿Qué pasa? (opcional)</label><input id="av-que" name="descripcion" type="text" maxlength="200"></div>
<div class="campo campo--check"><input id="av-priv" name="privacidad" type="checkbox" required><label for="av-priv">Acepto la <a href="{L("politica-de-privacidad/")}">política de privacidad</a>.</label></div>
<button class="btn btn-llamar btn-grande" type="submit" data-evento="formulario">Solicitar aviso</button>
</form>
</div></section>''')
    return "\n".join(out)
