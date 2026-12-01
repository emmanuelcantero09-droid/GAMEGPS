# GAME GPS · Web

Web de presentación de **GAME GPS** (versión beta). Punto de entrada:
`web/index.html`.

La portada es un único archivo HTML con el CSS y el JavaScript integrados: no usa
frameworks, ni CDN, ni Google Fonts, ni Google Maps. El teléfono de la portada y
los iconos están dibujados con SVG/CSS dentro del propio archivo.

### Vistas por actor (`web/vistas.html`)

Segundo punto de entrada del front-end: contiene la **vista del Viajero**
(registro/login, mapa, búsqueda, tienda, retos y reportes) y el **panel del
Administrador** (usuarios, catálogo, misiones y lugares). Se abre desde el enlace
**Actores** de la portada y usa los archivos `css/base.css`, `css/usuario.css`,
`css/admin.css`, `css/responsive.css`, `js/datos.js`, `js/usuario.js` y
`js/admin.js`. Para la demo funciona aunque se abra con doble clic: `datos.js`
usa localStorage cuando no hay API. Leaflet y FontAwesome se cargan desde CDN
solo en esta vista de demostración.

La web promociona la app y muestra lo que se puede hacer: funciones, skins,
estado real de la beta y botón de descarga del APK.

## Descarga

El botón apunta al APK real del proyecto:

```
../build/app/outputs/flutter-apk/app-release.apk
```

La ruta empieza con `../` porque el HTML está dentro de `web/`. Si mueves el
archivo a otra carpeta, ajusta ese `href`.

> Antes de publicar en Internet: el APK es local. Súbelo a una URL pública y
> cambia ese `href`, o el botón no funcionará fuera de tu PC.

## Cómo verla

Abre `web/index.html` con doble clic en el navegador. Si prefieres servirla por HTTP:

```bash
python3 -m http.server 8000
# http://localhost:8000/web/
```

## Archivos de la web de actores

Las carpetas `css/`, `js/` e `img/` soportan `vistas.html`: son el front-end de
demo de Viajero y Administrador. La portada promocional (`index.html`) sigue siendo
independiente y no las necesita. Se conserva además una copia del antiguo
`index.html` en `/tmp/opencode/geoquest-index-backup.html`.
