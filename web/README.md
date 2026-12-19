# GAME GPS · Web pública

Sitio oficial de **GAME GPS** con estética **Hallownest (Hollow Knight)**, optimizado para buscadores (Google SEO) y descarga segura en móviles Android.

## Archivos principales

- `web/index.html`: portada pública con selector interactivo de los 4 reinos (Noche, Niebla, Cristal y Carmesí), los 6 símbolos del mapa, sección de descarga segura (HTTPS + huella SHA-256 + guía de instalación Android), FAQ y datos estructurados JSON-LD (`SoftwareApplication` + `FAQPage`).
- `web/robots.txt` y `web/sitemap.xml`: configuración para rastreo e indexación en Google.
- `web/manifest.webmanifest`: metadatos de aplicación web para navegadores móviles.
- `web/vistas.html`: demo interactiva de Viajero y Administrador.
- `web/gamegps-aventura.html`: minijuego de misiones del proyecto.
- `.github/workflows/pages.yml`: publicación automática de `web/` en **GitHub Pages**.

## Cómo publicar en Internet y aparecer en Google

1. **Subir cambios a GitHub (`main`)**:
   ```bash
   git add web .github/workflows/pages.yml
   git commit -m "Publicar web estilo Hollow Knight con SEO y descarga segura"
   git push origin main
   ```
2. **Activar GitHub Pages** en `Settings → Pages → Source: GitHub Actions`. La web quedará pública en:
   `https://emmanuelcantero09-droid.github.io/GAMEGPS/`
3. **Subir el APK seguro a GitHub Releases**:
   - En tu repositorio de GitHub entra a **Releases → Draft a new release** (por ejemplo etiqueta `v0.1.0`).
   - Sube tu APK compilado renombrado como **`game-gps-android.apk`** para que el enlace directo `.../releases/latest/download/game-gps-android.apk` descargue siempre la última versión por HTTPS.
   - Si compilas una versión nueva, actualiza la versión, el peso y el hash **SHA-256** en `web/index.html`.
4. **Indexar en Google (Google Search Console)**:
   - Entra a [search.google.com/search-console](https://search.google.com/search-console) y añade la propiedad `https://emmanuelcantero09-droid.github.io/GAMEGPS/`.
   - Envía el mapa del sitio `sitemap.xml` y solicita indexación de la página principal con **Inspección de URLs**.
