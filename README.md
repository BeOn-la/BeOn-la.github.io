# Web BeOn 2026 — código

Sitio de una sola página, en dos idiomas, que reemplaza al WordPress actual de beonglobal.co.

## Qué hay en este paquete

| Archivo / carpeta | Para qué sirve |
| --- | --- |
| `beon-es.html` | Sitio en español (neutro, LatAm). Archivo único: CSS, JS e imágenes van embebidos. |
| `beon-en.html` | Sitio en inglés. Mismo diseño. |
| `logos_blancos/` | Logos de clientes, BeOn y certificaciones en PNG blanco con fondo transparente. |
| `fuente/` | Generador que arma los dos HTML desde una sola plantilla (ver "Editar textos"). |

Los dos HTML están enlazados entre sí por el selector EN · ES, así que tienen que publicarse en la misma carpeta y conservar estos nombres de archivo.

## Publicarlo

Es HTML estático: no necesita base de datos ni PHP. Sirve cualquier hosting (Netlify, Vercel, Cloudflare Pages, GitHub Pages o el mismo hosting actual).

1. Subir `beon-es.html` y `beon-en.html`. Si el español va a ser la portada, publicarlo también como `index.html`.
2. Revisar las etiquetas `hreflang` del `<head>`. Hoy apuntan a `https://www.beonglobal.co/` (ES) y `https://www.beonglobal.co/en/` (EN); hay que ajustarlas a las URLs finales.
3. Después de publicar, hacer un envío real del formulario de contacto. Formspree puede pedir confirmar hello@beon.la con el primer mensaje.

## Integraciones ya configuradas

Están en el bloque `CONFIGURACIÓN EDITABLE`, al final de cada HTML:

- `FORM_ENDPOINT`: Formspree `https://formspree.io/f/xljbvkbo`. Los mensajes llegan a hello@beon.la.
- `GA_ID`: Google Analytics `G-P9RQBJTC71`. Solo se carga si el visitante acepta las cookies (banner RGPD).
- `VIDEOS`: lista de videos de YouTube (por `id`) o de archivos `.mp4` (por `src`).
- `HERO_VIDEO`: URL opcional de un `.mp4` para el fondo de la portada. Vacío = sin video.

## Pendiente: feed de LinkedIn

Para que las novedades se actualicen solas hay que contratar un widget (Elfsight, Curator.io o SociableKIT) y pegar su código dentro de `<div id="linkedin-feed">`. El lugar exacto está marcado con comentarios en el HTML. Mientras tanto se muestra una tarjeta que lleva a la página de LinkedIn de BeOn.

## Editar textos

**Cambio puntual:** se puede editar directamente cualquiera de los dos HTML.

**Cambio que afecta a los dos idiomas o a la estructura:** conviene usar el generador.

1. Editar `fuente/template.html` (estructura y estilos), `fuente/content_v2.py` (textos de la versión actual, ES y EN: hero, fichas de soluciones, BeOn AI, Nosotros, próximos pasos) o `fuente/content.py` (textos base, legales, videos y novedades).
2. Los logos de clientes y su orden están en `fuente/clients.py` y `fuente/clientlogos/`.
3. Ejecutar `python3 fuente/build.py` (requiere Python 3.10 o superior). Regenera `beon-es.html` y `beon-en.html`.

Reglas de contenido:

- **Tono en español:** neutro (México y Chile), profesional y con tuteo. Nunca voseo.
- **Nombres:** se escriben "BeOn dComm" y "BeOn AI", separados.
- **Digital Sales Tracking:** se presenta como "tablero dinámico". No se menciona Power BI.

## Logos de clientes

Para agregar un logo:

1. Guardar un PNG blanco con fondo transparente en `fuente/clientlogos/<nombre>.png`, de 90 px de alto como máximo.
2. Agregar la línea correspondiente en `fuente/clients.py`.

Si no hay archivo, el generador muestra el nombre de la marca en texto. Hoy los 46 clientes tienen logo.

Los logos de las soluciones (PeS, Digital Sales Tracking, dComm GPS, dComm IQ, PDP Booster, eContent Factory, eCatalog, eStore Management, Retail Media Hub y dComm Black Belt) están en `fuente/sollogos/`.

## Publicar después de editar

`build.py` genera `beon-es.html` y `beon-en.html`, que son la versión de vista previa. El sitio publicado (`index.html` y `en/index.html` del paquete de producción) lleva además ajustes de producción: links de idioma a `/` y `/en/`, canonical, imagen para compartir y Analytics. Para un cambio de texto puntual, lo más simple es editar directamente `index.html` y `en/index.html` en el servidor. Para un cambio grande, pedir a BeOn que regenere el paquete de producción.
