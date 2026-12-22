// Publica el sitio estático (v3): copia los archivos de la raíz del repo a dist/,
// que es la carpeta que el workflow sube a Hostinger. Sin dependencias.
// El React/Vite anterior vive en legacy-react/ (ver legacy-react/README.md).
import { cpSync, existsSync, mkdirSync, rmSync } from 'node:fs'
import { fileURLToPath } from 'node:url'

const root = fileURLToPath(new URL('..', import.meta.url))
const dist = `${root}dist`
const entries = ['index.html', 'about', 'services', 'projects', 'contact', 'privacy-policy', 'assets', 'robots.txt', 'sitemap.xml', '404.html', 'favicon.ico', '.htaccess']
const required = ['index.html', 'about/index.html', 'services/index.html', 'projects/index.html', 'contact/index.html', 'privacy-policy/index.html', 'assets/site.css', 'assets/site.js', 'robots.txt', 'sitemap.xml', '404.html', 'favicon.ico', '.htaccess']

for (const f of required) {
  if (!existsSync(`${root}${f}`)) {
    console.error(`Falta ${f} en la raíz del repositorio`)
    process.exit(1)
  }
}
rmSync(dist, { recursive: true, force: true })
mkdirSync(dist, { recursive: true })
for (const e of entries) cpSync(`${root}${e}`, `${dist}/${e}`, { recursive: true })
console.log(`Sitio estático copiado a dist/: ${entries.join(', ')}`)
