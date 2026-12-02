// Publica el sitio estático v3: copia site-v3/ a dist/ (la carpeta que sube el workflow a Hostinger).
// Para compilar el sitio React/Vite anterior usa: npm run build:react
import { cpSync, existsSync, rmSync } from 'node:fs'
import { fileURLToPath } from 'node:url'

const root = fileURLToPath(new URL('..', import.meta.url))
const src = `${root}site-v3`
const dist = `${root}dist`

for (const f of ['index.html', 'services/index.html', 'projects/index.html', 'assets/site.css', 'assets/site.js']) {
  if (!existsSync(`${src}/${f}`)) {
    console.error(`Falta site-v3/${f}`)
    process.exit(1)
  }
}
rmSync(dist, { recursive: true, force: true })
cpSync(src, dist, { recursive: true })
console.log('site-v3 copiado a dist/')
