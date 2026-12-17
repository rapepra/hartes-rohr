# PENDIENTES · Web Hartes Rohr

Marcadores que hay que sustituir por datos reales antes de publicar (o justo después).
Generado el 17/12/2026 recorriendo todos los HTML. Cuando cambies un dato, búscalo en todo el proyecto: se repite en varias páginas.

## Bloques ocultos hasta tener datos reales

Las reseñas, las fotos (FOTO REAL), los casos reales y la foto a sangre del hero están en el HTML pero con el atributo `hidden`, para que no se vean marcadores en la web publicada. Cada bloque va precedido de un comentario `<!-- [DATO REAL PENDIENTE] ... -->`. Al rellenarlo, quita `hidden`. Las secciones «Casos reales» de los servicios y de /opiniones/ están ocultas enteras.

## Datos generales (afectan a todo el sitio)

- **Ficha de Google**: sustituir el enlace provisional de búsqueda (`https://www.google.com/maps/search/?api=1&query=Hartes+Rohr...`) por la URL real de la ficha en todos los HTML, en el JSON-LD (`sameAs`) y en `llms.txt` / `llms-full.txt`. Marcado con `<!-- URL DE LA FICHA A CONFIRMAR -->`.
- **Valoración 4,6 ★ / 81 reseñas**: actualizar en cada sitio marcado con `<!-- ACTUALIZAR VALORACIÓN -->` (cabecera de cada página antes del JSON-LD, bloque de confianza, pie, reseñas) y en `llms.txt`.
- **Redes sociales**: añadir las URL reales al array `sameAs` del JSON-LD (bloque LocalBusiness) cuando existan. [URL A CONFIRMAR]
- **Coordenadas**: el JSON-LD usa 40.3797, -3.6086 para Avda. de Santa Eugenia, 52. Verificar con Google Maps.
- **Analítica**: escribir el ID de GA4 en `<meta name="ga-id" content="">` del `<head>` de cada página (vacío = no se carga nada).
- **Tiempos de llegada por zona**: son estimaciones por trayecto; confirmarlos con la empresa.
- **Fotos**: `img/og.jpg` es una imagen de marca provisional. Las fotos reales deben ir en WebP/AVIF en `/img/` con `<picture>`, `width`, `height` y `loading="lazy"` (plantilla comentada junto a cada marcador).

## Marcadores por tipo y página

### <!-- ACTUALIZAR VALORACIÓN -->
- `/404.html` (2 veces)
- `/aviso-legal/` (2 veces)
- `/comunidades-y-empresas/` (2 veces)
- `/contacto/gracias/` (2 veces)
- `/contacto/` (2 veces)
- `/guias/cada-cuanto-revisar-el-aire-acondicionado/` (2 veces)
- `/guias/como-purgar-un-radiador/` (2 veces)
- `/guias/cuanto-cuesta-un-desatasco-en-madrid/` (2 veces)
- `/guias/` (2 veces)
- `/guias/por-que-salta-el-diferencial/` (2 veces)
- `/guias/que-es-el-boletin-electrico/` (2 veces)
- `/guias/que-hacer-si-se-inunda-el-bano/` (2 veces)
- `/` (5 veces)
- `/opiniones/` (5 veces)
- `/politica-de-cookies/` (2 veces)
- `/politica-de-privacidad/` (2 veces)
- `/precios/` (2 veces)
- `/servicios/boletin-electrico-madrid/` (3 veces)
- `/servicios/calefaccion-radiadores-madrid/` (3 veces)
- `/servicios/calentadores-termos-calderas-madrid/` (3 veces)
- `/servicios/desatascos-madrid/` (3 veces)
- `/servicios/electricista-urgente-madrid/` (3 veces)
- `/servicios/fontanero-urgente-madrid/` (3 veces)
- `/servicios/fugas-de-agua-madrid/` (3 veces)
- `/servicios/` (3 veces)
- `/servicios/instalacion-aire-acondicionado-madrid/` (3 veces)
- `/servicios/reformas-bano-cocina-madrid/` (3 veces)
- `/servicios/reparacion-mantenimiento-aire-acondicionado-madrid/` (3 veces)
- `/sobre-nosotros/` (3 veces)
- `/zonas/arganda-del-rey/` (4 veces)
- `/zonas/coslada/` (4 veces)
- `/zonas/ensanche-de-vallecas/` (4 veces)
- `/zonas/getafe/` (4 veces)
- `/zonas/` (2 veces)
- `/zonas/moratalaz/` (4 veces)
- `/zonas/puente-de-vallecas/` (4 veces)
- `/zonas/rivas-vaciamadrid/` (4 veces)
- `/zonas/san-fernando-de-henares/` (4 veces)
- `/zonas/santa-eugenia/` (4 veces)
- `/zonas/valdebernardo/` (4 veces)
- `/zonas/vicalvaro/` (4 veces)
- `/zonas/villa-de-vallecas/` (4 veces)

### <!-- URL DE LA FICHA A CONFIRMAR -->
- `/404.html`
- `/aviso-legal/`
- `/comunidades-y-empresas/`
- `/contacto/gracias/`
- `/contacto/` (2 veces)
- `/guias/cada-cuanto-revisar-el-aire-acondicionado/`
- `/guias/como-purgar-un-radiador/`
- `/guias/cuanto-cuesta-un-desatasco-en-madrid/`
- `/guias/`
- `/guias/por-que-salta-el-diferencial/`
- `/guias/que-es-el-boletin-electrico/`
- `/guias/que-hacer-si-se-inunda-el-bano/`
- `/` (2 veces)
- `/opiniones/` (2 veces)
- `/politica-de-cookies/`
- `/politica-de-privacidad/`
- `/precios/`
- `/servicios/boletin-electrico-madrid/`
- `/servicios/calefaccion-radiadores-madrid/`
- `/servicios/calentadores-termos-calderas-madrid/`
- `/servicios/desatascos-madrid/`
- `/servicios/electricista-urgente-madrid/`
- `/servicios/fontanero-urgente-madrid/`
- `/servicios/fugas-de-agua-madrid/`
- `/servicios/`
- `/servicios/instalacion-aire-acondicionado-madrid/`
- `/servicios/reformas-bano-cocina-madrid/`
- `/servicios/reparacion-mantenimiento-aire-acondicionado-madrid/`
- `/sobre-nosotros/`
- `/zonas/arganda-del-rey/` (2 veces)
- `/zonas/coslada/` (2 veces)
- `/zonas/ensanche-de-vallecas/` (2 veces)
- `/zonas/getafe/` (2 veces)
- `/zonas/`
- `/zonas/moratalaz/` (2 veces)
- `/zonas/puente-de-vallecas/` (2 veces)
- `/zonas/rivas-vaciamadrid/` (2 veces)
- `/zonas/san-fernando-de-henares/` (2 veces)
- `/zonas/santa-eugenia/` (2 veces)
- `/zonas/valdebernardo/` (2 veces)
- `/zonas/vicalvaro/` (2 veces)
- `/zonas/villa-de-vallecas/` (2 veces)

### <!-- URL DE RESEÑA A CONFIRMAR -->
- `/opiniones/`

### [ALBAÑILERÍA PROPIA O SUBCONTRATADA A CONFIRMAR]
- `/servicios/reformas-bano-cocina-madrid/`

### [AYUDAS A CONFIRMAR]
- `/servicios/reformas-bano-cocina-madrid/`

### [CALDERAS DE GASÓLEO A CONFIRMAR]
- `/zonas/arganda-del-rey/`

### [CASO REAL 1: qué pasaba, qué hicimos y cuánto se tardó]
- `/opiniones/`

### [CASO REAL 1: título, barrio y servicio]
- `/opiniones/`

### [CASO REAL 2: qué pasaba, qué hicimos y cuánto se tardó]
- `/opiniones/`

### [CASO REAL 2: título, barrio y servicio]
- `/opiniones/`

### [CASO REAL 3: qué pasaba, qué hicimos y cuánto se tardó]
- `/opiniones/`

### [CASO REAL 3: título, barrio y servicio]
- `/opiniones/`

### [CASO REAL: barrio, avería, solución y tiempo empleado]
- `/servicios/boletin-electrico-madrid/`
- `/servicios/calefaccion-radiadores-madrid/`
- `/servicios/calentadores-termos-calderas-madrid/`
- `/servicios/desatascos-madrid/`
- `/servicios/electricista-urgente-madrid/`
- `/servicios/fontanero-urgente-madrid/`
- `/servicios/fugas-de-agua-madrid/`
- `/servicios/instalacion-aire-acondicionado-madrid/`
- `/servicios/reformas-bano-cocina-madrid/`
- `/servicios/reparacion-mantenimiento-aire-acondicionado-madrid/`

### [CERTIFICADO A CONFIRMAR: instalador electricista, gas, gases fluorados]
- `/sobre-nosotros/`

### [CERTIFICADO A CONFIRMAR: nº de empresa instaladora en el registro de la Comunidad de Madrid]
- `/aviso-legal/`

### [CERTIFICADO DE GASES FLUORADOS A CONFIRMAR]
- `/servicios/reparacion-mantenimiento-aire-acondicionado-madrid/`

### [CERTIFICADO DE MANIPULACIÓN DE GASES FLUORADOS A CONFIRMAR]
- `/servicios/instalacion-aire-acondicionado-madrid/`

### [CONDICIONES A CONFIRMAR]
- `/comunidades-y-empresas/`
- `/guias/cuanto-cuesta-un-desatasco-en-madrid/`

### [CONDICIONES DE PRESUPUESTO A CONFIRMAR]
- `/precios/`

### [CONDICIONES Y PRECIO DEL MANTENIMIENTO A CONFIRMAR]
- `/comunidades-y-empresas/`

### [CÁMARA DE INSPECCIÓN A CONFIRMAR]
- `/servicios/desatascos-madrid/`

### [EMPRESA INSTALADORA AUTORIZADA / Nº REGISTRO A CONFIRMAR]
- `/servicios/boletin-electrico-madrid/`

### [EQUIPO DE DETECCIÓN A CONFIRMAR]
- `/servicios/fugas-de-agua-madrid/`

### [FORMAS DE PAGO A CONFIRMAR]
- `/servicios/fontanero-urgente-madrid/`

### [FOTO REAL: antes y después de cambio de bañera por plato de ducha (antes)]
- `/servicios/reformas-bano-cocina-madrid/`

### [FOTO REAL: antes y después de cambio de bañera por plato de ducha (después)]
- `/servicios/reformas-bano-cocina-madrid/`

### [FOTO REAL: caso 1 antes]
- `/opiniones/`

### [FOTO REAL: caso 1 después]
- `/opiniones/`

### [FOTO REAL: caso 2 antes]
- `/opiniones/`

### [FOTO REAL: caso 2 después]
- `/opiniones/`

### [FOTO REAL: caso 3 antes]
- `/opiniones/`

### [FOTO REAL: caso 3 después]
- `/opiniones/`

### [FOTO REAL: cuadro eléctrico nuevo instalado para boletín (antes)]
- `/servicios/boletin-electrico-madrid/`

### [FOTO REAL: cuadro eléctrico nuevo instalado para boletín (después)]
- `/servicios/boletin-electrico-madrid/`

### [FOTO REAL: desatasco de bajante en un portal (antes)]
- `/servicios/desatascos-madrid/`

### [FOTO REAL: desatasco de bajante en un portal (después)]
- `/servicios/desatascos-madrid/`

### [FOTO REAL: electricista revisando cuadro eléctrico (antes)]
- `/servicios/electricista-urgente-madrid/`

### [FOTO REAL: electricista revisando cuadro eléctrico (después)]
- `/servicios/electricista-urgente-madrid/`

### [FOTO REAL: equipo de Hartes Rohr junto a la furgoneta]
- `/sobre-nosotros/`

### [FOTO REAL: fontanero reparando una tubería bajo el fregadero (antes)]
- `/servicios/fontanero-urgente-madrid/`

### [FOTO REAL: fontanero reparando una tubería bajo el fregadero (después)]
- `/servicios/fontanero-urgente-madrid/`

### [FOTO REAL: humedad en techo localizada y reparada (antes)]
- `/servicios/fugas-de-agua-madrid/`

### [FOTO REAL: humedad en techo localizada y reparada (después)]
- `/servicios/fugas-de-agua-madrid/`

### [FOTO REAL: limpieza de unidad interior de aire acondicionado (antes)]
- `/servicios/reparacion-mantenimiento-aire-acondicionado-madrid/`

### [FOTO REAL: limpieza de unidad interior de aire acondicionado (después)]
- `/servicios/reparacion-mantenimiento-aire-acondicionado-madrid/`

### [FOTO REAL: radiador reparado un viernes por la tarde (antes)]
- `/servicios/calefaccion-radiadores-madrid/`

### [FOTO REAL: radiador reparado un viernes por la tarde (después)]
- `/servicios/calefaccion-radiadores-madrid/`

### [FOTO REAL: técnico reparando caldera (antes)]
- `/servicios/calentadores-termos-calderas-madrid/`

### [FOTO REAL: técnico reparando caldera (después)]
- `/servicios/calentadores-termos-calderas-madrid/`

### [FOTO REAL: unidad exterior de aire acondicionado instalada en terraza (antes)]
- `/servicios/instalacion-aire-acondicionado-madrid/`

### [FOTO REAL: unidad exterior de aire acondicionado instalada en terraza (después)]
- `/servicios/instalacion-aire-acondicionado-madrid/`

### [GARANTÍA A CONFIRMAR]
- `/servicios/instalacion-aire-acondicionado-madrid/`
- `/servicios/reformas-bano-cocina-madrid/`

### [HABILITACIÓN DE GAS / EMPRESA INSTALADORA A CONFIRMAR]
- `/servicios/calentadores-termos-calderas-madrid/`

### [HORARIO NOCTURNO A CONFIRMAR]
- `/precios/`

### [INSTALADOR ELECTRICISTA AUTORIZADO / Nº REGISTRO A CONFIRMAR]
- `/servicios/electricista-urgente-madrid/`

### [IVA INCLUIDO O NO: A CONFIRMAR]
- `/precios/`
- `/servicios/boletin-electrico-madrid/`
- `/servicios/calefaccion-radiadores-madrid/`
- `/servicios/calentadores-termos-calderas-madrid/`
- `/servicios/desatascos-madrid/`
- `/servicios/electricista-urgente-madrid/`
- `/servicios/fontanero-urgente-madrid/`
- `/servicios/fugas-de-agua-madrid/`
- `/servicios/instalacion-aire-acondicionado-madrid/`
- `/servicios/reformas-bano-cocina-madrid/`
- `/servicios/reparacion-mantenimiento-aire-acondicionado-madrid/`

### [MANTENIMIENTO DE SALAS DE CALDERAS A CONFIRMAR]
- `/zonas/moratalaz/`

### [MARCAS A CONFIRMAR]
- `/servicios/calentadores-termos-calderas-madrid/`
- `/servicios/instalacion-aire-acondicionado-madrid/`
- `/servicios/reparacion-mantenimiento-aire-acondicionado-madrid/`

### [ORIGEN DE «HARTES» Y DEL NOMBRE A CONFIRMAR POR LA EMPRESA]
- `/sobre-nosotros/`

### [PLAZO A CONFIRMAR]
- `/guias/que-es-el-boletin-electrico/`
- `/servicios/boletin-electrico-madrid/`

### [PLAZO HABITUAL A CONFIRMAR]
- `/servicios/reformas-bano-cocina-madrid/`

### [PLAZOS A CONFIRMAR]
- `/servicios/reformas-bano-cocina-madrid/`

### [PLAZOS DE TRAMITACIÓN A CONFIRMAR]
- `/servicios/boletin-electrico-madrid/`

### [PRECIO A CONFIRMAR]
- `/guias/cuanto-cuesta-un-desatasco-en-madrid/` (4 veces)
- `/precios/` (40 veces)
- `/servicios/boletin-electrico-madrid/` (4 veces)
- `/servicios/calefaccion-radiadores-madrid/` (4 veces)
- `/servicios/calentadores-termos-calderas-madrid/` (4 veces)
- `/servicios/desatascos-madrid/` (4 veces)
- `/servicios/electricista-urgente-madrid/` (4 veces)
- `/servicios/fontanero-urgente-madrid/` (4 veces)
- `/servicios/fugas-de-agua-madrid/` (4 veces)
- `/servicios/instalacion-aire-acondicionado-madrid/` (4 veces)
- `/servicios/reformas-bano-cocina-madrid/` (4 veces)
- `/servicios/reparacion-mantenimiento-aire-acondicionado-madrid/` (4 veces)
- `/zonas/rivas-vaciamadrid/`
- `/zonas/santa-eugenia/`

### [PROVEEDOR A CONFIRMAR: Netlify u otro]
- `/politica-de-privacidad/`

### [PROVEEDOR A CONFIRMAR]
- `/politica-de-privacidad/`

### [RESEÑA REAL DE GOOGLE: nombre, estrellas, texto, fecha — cliente de Arganda del Rey]
- `/zonas/arganda-del-rey/` (3 veces)

### [RESEÑA REAL DE GOOGLE: nombre, estrellas, texto, fecha — cliente de Coslada]
- `/zonas/coslada/` (3 veces)

### [RESEÑA REAL DE GOOGLE: nombre, estrellas, texto, fecha — cliente de Ensanche de Vallecas]
- `/zonas/ensanche-de-vallecas/` (3 veces)

### [RESEÑA REAL DE GOOGLE: nombre, estrellas, texto, fecha — cliente de Getafe]
- `/zonas/getafe/` (3 veces)

### [RESEÑA REAL DE GOOGLE: nombre, estrellas, texto, fecha — cliente de Moratalaz]
- `/zonas/moratalaz/` (3 veces)

### [RESEÑA REAL DE GOOGLE: nombre, estrellas, texto, fecha — cliente de Puente de Vallecas]
- `/zonas/puente-de-vallecas/` (3 veces)

### [RESEÑA REAL DE GOOGLE: nombre, estrellas, texto, fecha — cliente de Rivas-Vaciamadrid]
- `/zonas/rivas-vaciamadrid/` (3 veces)

### [RESEÑA REAL DE GOOGLE: nombre, estrellas, texto, fecha — cliente de San Fernando de Henares]
- `/zonas/san-fernando-de-henares/` (3 veces)

### [RESEÑA REAL DE GOOGLE: nombre, estrellas, texto, fecha — cliente de Santa Eugenia]
- `/zonas/santa-eugenia/` (3 veces)

### [RESEÑA REAL DE GOOGLE: nombre, estrellas, texto, fecha — cliente de Valdebernardo]
- `/zonas/valdebernardo/` (3 veces)

### [RESEÑA REAL DE GOOGLE: nombre, estrellas, texto, fecha — cliente de Vicálvaro]
- `/zonas/vicalvaro/` (3 veces)

### [RESEÑA REAL DE GOOGLE: nombre, estrellas, texto, fecha — cliente de Villa de Vallecas]
- `/zonas/villa-de-vallecas/` (3 veces)

### [RESEÑA REAL DE GOOGLE: nombre, estrellas, texto, fecha]
- `/` (6 veces)
- `/opiniones/` (6 veces)

### [REVISAR CON ASESOR LEGAL]
- `/aviso-legal/`
- `/politica-de-cookies/`
- `/politica-de-privacidad/`

### [REVISAR LISTADO DEFINITIVO DE COOKIES CON ASESOR LEGAL]
- `/politica-de-cookies/`

### [REVISIÓN OFICIAL DE CALDERA A CONFIRMAR]
- `/servicios/calentadores-termos-calderas-madrid/`

### [REVISIÓN TERMOGRÁFICA A CONFIRMAR]
- `/zonas/san-fernando-de-henares/`

### [SEGURO DE RESPONSABILIDAD CIVIL A CONFIRMAR]
- `/comunidades-y-empresas/`

### [SUELO RADIANTE A CONFIRMAR]
- `/servicios/calefaccion-radiadores-madrid/`

### [TOMO, FOLIO, HOJA E INSCRIPCIÓN A CONFIRMAR]
- `/aviso-legal/`
