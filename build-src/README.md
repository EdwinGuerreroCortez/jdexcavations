# build-src — generador del sitio v3

`build.py` genera `index.html`, `services/index.html`, `projects/index.html`, `robots.txt` y `sitemap.xml` en la **raíz del repositorio**
(`SITE = https://jdexcavations.com`, `INDEX = True`). Uso: `npm run generate` y hacer commit de los archivos generados.
**Python 3 solo se necesita para este comando** (`scripts/generate.mjs` prueba `python3`, `python` y `py -3`); no se necesita para `npm run dev` (http://localhost:4322/, solo Node) ni para `npm run build`.
`assets/site.css` y `assets/site.js` se editan directamente.
