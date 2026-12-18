/*! © 2026 Presupuesta Estudios para HARTES ROHR SERVICIOS SL. Todos los derechos reservados. Ref. PE-HR-2026-90dd8976 */
/* Aviso de cookies sin librerías. La analítica solo se carga si se acepta. */
(function(d,w){var K="hr-cookies",b=d.getElementById("aviso-cookies"),c=null;
try{c=localStorage.getItem(K)}catch(e){}
function ga(){var m=d.querySelector('meta[name="ga-id"]'),id=m&&m.content;if(!id||w.gtag)return;
var s=d.createElement("script");s.async=1;s.src="https://www.googletagmanager.com/gtag/js?id="+id;d.head.appendChild(s);
w.dataLayer=w.dataLayer||[];w.gtag=function(){dataLayer.push(arguments)};gtag("js",new Date());gtag("config",id);
d.addEventListener("click",function(e){var t=e.target.closest("a[data-evento]");if(t)gtag("event",t.getAttribute("data-evento"),{pagina:location.pathname})});
d.addEventListener("submit",function(e){if(e.target.getAttribute("data-evento"))gtag("event","formulario",{pagina:location.pathname})})}
function guarda(v){try{localStorage.setItem(K,v)}catch(e){}if(b)b.hidden=true;if(v==="si")ga()}
if(c==="si")ga();else if(!c&&b)b.hidden=false;
d.addEventListener("click",function(e){var t=e.target.closest("[data-cookies]");if(!t)return;var v=t.getAttribute("data-cookies");
if(v==="config"){if(b){b.hidden=false;var x=b.querySelector("button");x&&x.focus()}}else guarda(v)})})(document,window);
