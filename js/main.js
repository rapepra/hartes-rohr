/*! © 2026 Presupuesta Estudios para HARTES ROHR SERVICIOS SL. Todos los derechos reservados. Ref. PE-HR-2026-90dd8976 */
/* Hartes Rohr · asistente rápido de avería y relleno del formulario de contacto. Sin dependencias. */
(function (d) {
  var A_MANO = {
    fontaneria: "Ubicación de la llave de paso general, fotos de la fuga o del atasco y, si afecta a vecinos, sus datos de contacto.",
    electricidad: "Qué interruptor del cuadro ha saltado, qué aparatos estaban encendidos y una foto del cuadro eléctrico.",
    clima: "Marca y modelo del equipo, el código de error si aparece y una foto de la unidad interior y exterior."
  };
  var SERVICIO = {
    fontaneria: { si: "Fontanero urgente", no: "Fugas de agua" },
    electricidad: { si: "Electricista urgente", no: "Electricista urgente" },
    clima: { si: "Reparación y mantenimiento de aire acondicionado", no: "Reparación y mantenimiento de aire acondicionado" }
  };
  var TEL = '<a class="btn btn-llamar" href="tel:+34912802516" data-evento="llamada">Llamar ahora · 912 80 25 16</a>';

  function prioridad(urg, zona) {
    if (urg === "si" && zona === "sureste") return "Urgencia en el sureste: salimos al momento y solemos llegar en unos 30 minutos.";
    if (urg === "si") return "Urgencia fuera del sureste: al llamar te damos la hora exacta de llegada según el técnico disponible y el tráfico.";
    return "Aviso programado: te damos cita con franja horaria cerrada y el precio orientativo antes de ir.";
  }
  function cliente(c) {
    if (c === "comunidad") return "Comunidad: facturamos a nombre de la comunidad con el visto bueno del administrador e informe con fotos.";
    if (c === "empresa") return "Empresa: podemos ir fuera de horario y facturamos con los datos fiscales de tu empresa.";
    return "Particular: precio cerrado antes de empezar y factura del trabajo.";
  }

  var f = d.querySelector("[data-asistente]");
  if (f) {
    var out = d.querySelector("[data-resultado]");
    var pinta = function () {
      var v = function (n) { var e = f.elements[n]; return e.value || (f.querySelector('[name="' + n + '"]:checked') || {}).value; };
      var esp = v("servicio"), urg = v("urgente"), cli = v("cliente"), zona = v("zona");
      var q = "?servicio=" + encodeURIComponent(SERVICIO[esp][urg]) + "&urgente=" + urg + "&cliente=" + cli + "&zona=" + zona;
      var form = '<a class="btn btn-claro" href="' + f.getAttribute("action") + q + '#formulario" data-evento="formulario">Enviar formulario ya rellenado</a>';
      out.innerHTML = '<p class="etiqueta"><span>Resultado</span></p><dl class="resultado">' +
        "<dt>Ten a mano</dt><dd>" + A_MANO[esp] + "</dd>" +
        "<dt>Cómo priorizamos tu aviso</dt><dd>" + prioridad(urg, zona) + "</dd>" +
        "<dt>Tipo de cliente</dt><dd>" + cliente(cli) + "</dd></dl>" +
        '<div class="botones">' + (urg === "si" ? TEL + form : form + TEL) + "</div>";
    };
    f.addEventListener("change", pinta);
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      var a = out.querySelector('a[href*="servicio="]');
      if (a) location.href = a.href;
    });
    pinta();
  }

  // Contacto: rellena el formulario con lo elegido en el asistente
  var c = d.querySelector('form[name="contacto"]');
  if (c && location.search) {
    var p = new URLSearchParams(location.search);
    var s = c.elements.servicio, u = p.get("urgente");
    if (s && p.get("servicio")) s.value = p.get("servicio");
    if (u) { var r = c.querySelector('input[name="urgente"][value="' + u + '"]'); if (r) r.checked = true; }
    var extra = [p.get("cliente"), p.get("zona")].filter(Boolean).join(" · ");
    if (extra && c.elements.descripcion && !c.elements.descripcion.value) c.elements.descripcion.value = "[" + extra + "] ";
  }
})(document);
