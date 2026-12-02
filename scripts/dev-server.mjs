// Servidor estático local, solo Node (sin dependencias ni Python).
// Uso: npm run dev  ->  http://localhost:4322/   (PORT=3000 npm run dev para cambiar el puerto)
import { createServer } from 'node:http'
import { createReadStream, statSync } from 'node:fs'
import { extname, join, normalize, sep } from 'node:path'
import { fileURLToPath } from 'node:url'

const root = fileURLToPath(new URL('..', import.meta.url)).replace(/[\\/]$/, '')
const port = Number(process.env.PORT) || 4322
const hidden = new Set(['node_modules', '.git', '.github', 'legacy-react', 'build-src', 'scripts', 'dist', 'package.json', 'package-lock.json', 'README.md'])
const mime = {
  '.html': 'text/html; charset=utf-8', '.css': 'text/css; charset=utf-8', '.js': 'text/javascript; charset=utf-8',
  '.mjs': 'text/javascript; charset=utf-8', '.json': 'application/json; charset=utf-8', '.xml': 'application/xml; charset=utf-8',
  '.txt': 'text/plain; charset=utf-8', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg',
  '.png': 'image/png', '.ico': 'image/x-icon', '.mp4': 'video/mp4', '.woff2': 'font/woff2', '.woff': 'font/woff',
}

const stat = (p) => { try { return statSync(p) } catch { return null } }
const send = (res, code, body, headers = {}) => { res.writeHead(code, { 'Content-Type': 'text/plain; charset=utf-8', ...headers }); res.end(body) }

createServer((req, res) => {
  if (req.method !== 'GET' && req.method !== 'HEAD') return send(res, 405, 'Método no permitido', { Allow: 'GET, HEAD' })
  let pathname
  try { pathname = decodeURIComponent(new URL(req.url, 'http://localhost').pathname) } catch { return send(res, 400, 'Solicitud inválida') }
  if (pathname.includes('\0')) return send(res, 400, 'Solicitud inválida')

  const rel = normalize(pathname).replace(/^[\\/]+/, '')
  const abs = join(root, rel)
  if (abs !== root && !abs.startsWith(root + sep)) return send(res, 403, 'Prohibido')
  const first = rel.split(/[\\/]/)[0]
  if (hidden.has(first) || rel.split(/[\\/]/).some((s) => s.startsWith('.') && s !== '')) return notFound(res)

  let file = abs
  let st = stat(file)
  if (st && st.isDirectory()) {
    if (!pathname.endsWith('/')) return send(res, 301, '', { Location: pathname + '/' })
    file = join(file, 'index.html')
    st = stat(file)
  }
  if (!st || !st.isFile()) return notFound(res)

  const type = mime[extname(file).toLowerCase()] || 'application/octet-stream'
  const headers = { 'Content-Type': type, 'Accept-Ranges': 'bytes', 'Cache-Control': 'no-cache' }
  const range = /^bytes=(\d*)-(\d*)$/.exec(req.headers.range || '')
  if (range && (range[1] || range[2])) {
    let start, end
    if (range[1] === '') { start = Math.max(st.size - Number(range[2]), 0); end = st.size - 1 }
    else { start = Number(range[1]); end = range[2] === '' ? st.size - 1 : Math.min(Number(range[2]), st.size - 1) }
    if (start >= st.size || start > end) return send(res, 416, '', { 'Content-Range': `bytes */${st.size}` })
    res.writeHead(206, { ...headers, 'Content-Range': `bytes ${start}-${end}/${st.size}`, 'Content-Length': end - start + 1 })
    if (req.method === 'HEAD') return res.end()
    return createReadStream(file, { start, end }).pipe(res)
  }
  res.writeHead(200, { ...headers, 'Content-Length': st.size })
  if (req.method === 'HEAD') return res.end()
  createReadStream(file).pipe(res)
}).listen(port, () => {
  console.log(`JD Excavation (v3) en http://localhost:${port}/  (Ctrl+C para detener)`)
}).on('error', (e) => {
  console.error(e.code === 'EADDRINUSE' ? `El puerto ${port} está ocupado. Usa otro: PORT=3000 npm run dev` : e.message)
  process.exit(1)
})

function notFound(res) {
  const page = stat(join(root, '404.html'))
  if (page && page.isFile()) { res.writeHead(404, { 'Content-Type': mime['.html'] }); return createReadStream(join(root, '404.html')).pipe(res) }
  send(res, 404, 'No encontrado (404)')
}
