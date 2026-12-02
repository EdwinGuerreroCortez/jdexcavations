# JD Excavation — sitio web (v3)

Sitio estático (HTML/CSS/JS planos) de jdexcavations.com: `/`, `/services/`, `/projects/`.

| Ruta | Contenido |
| --- | --- |
| `index.html`, `services/`, `projects/` | Páginas del sitio. |
| `assets/` | CSS, JS, fuentes self-hosted, imágenes webp y video. |
| `robots.txt`, `sitemap.xml` | SEO, con el dominio real. |
| `build-src/` | Generador de las páginas (`npm run generate`; requiere Python 3 solo para esto). |
| `scripts/dev-server.mjs` | Servidor local en Node para `npm run dev`. |
| `scripts/publish-static.mjs` | `npm run build`: copia el sitio a `dist/` (sin dependencias). |
| `legacy-react/` | Sitio React + Vite anterior, respaldo recuperable (ver su README para revertir). |

## Despliegue
Cada push a `main` ejecuta `.github/workflows/deploy.yml`: `npm ci`, `npm run build` (copia el sitio a `dist/`), verifica `dist/index.html`, `dist/services/index.html` y `dist/projects/index.html`, y sube `dist/*` por SCP a Hostinger.

## Desarrollo local (Windows, macOS, Linux)
Solo se necesita Node.js (el mismo del workflow, 22 o superior). No se necesita Python.

```
npm ci
npm run dev      # abre http://localhost:4322/  (otro puerto: PORT=3000 npm run dev; en PowerShell: $env:PORT=3000; npm run dev)
npm run build    # copia el sitio a dist/ (igual que el workflow)
```

Python 3 solo se necesita para `npm run generate` (regenerar las páginas desde `build-src/build.py`); si no está instalado, el comando lo avisa en español. No es necesario para `dev` ni `build`.
