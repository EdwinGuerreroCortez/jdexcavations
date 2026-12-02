# JD Excavation — sitio v3 (rediseño estático)

Desde este cambio, `npm run build` ya no compila React: ejecuta `scripts/publish-static.mjs`, que copia `site-v3/` a `dist/`.
El workflow `.github/workflows/deploy.yml` no cambió: sigue haciendo `npm ci`, `npm run build`, verifica `dist/` y sube `dist/*` por SCP a Hostinger.
El código React/Vite anterior sigue en el repositorio (`src/`, `index.html`, `services/`, `projects/`, `vite.config.js`) y se compila con `npm run build:react`.

- `site-v3/` — sitio listo para publicar: `/`, `/services/`, `/projects/`, `assets/` (CSS, JS, fuentes, imágenes webp, video), `robots.txt`, `sitemap.xml`.
- `site-v3-src/build.py` — genera los 3 HTML, `robots.txt` y `sitemap.xml` en `site-v3/` (`SITE = https://jdexcavations.com`, `INDEX = True`).
  Editar textos ahí y correr `python3 site-v3-src/build.py`; luego commit de `site-v3/`.
- `site-v3/assets/site.css` y `site.js` se editan directamente.

## Revertir al sitio React
Hacer `git revert` del merge de este PR (o volver `"build"` a `"vite build"` en `package.json`) y push a `main`.
