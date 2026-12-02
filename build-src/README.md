# build-src — generador del sitio v3

`build.py` genera `index.html`, `services/index.html`, `projects/index.html`, `robots.txt` y `sitemap.xml` en la **raíz del repositorio**
(`SITE = https://jdexcavations.com`, `INDEX = True`). Uso: `python3 build-src/build.py` (o `npm run generate`) y hacer commit de los archivos generados.
`assets/site.css` y `assets/site.js` se editan directamente.
