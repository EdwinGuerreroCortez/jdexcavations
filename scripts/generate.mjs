// Regenera las páginas del sitio (build-src/build.py). Python SOLO se necesita para esto:
// no hace falta para `npm run dev` ni para `npm run build`.
import { spawnSync } from 'node:child_process'
import { fileURLToPath } from 'node:url'

const root = fileURLToPath(new URL('..', import.meta.url))
const script = 'build-src/build.py'
const candidates = [['python3'], ['python'], ['py', '-3']]

for (const [cmd, ...args] of candidates) {
  // En Windows, `python3` puede ser el alias de la Microsoft Store: se comprueba que ejecute de verdad.
  const probe = spawnSync(cmd, [...args, '-c', 'import sys; sys.exit(0 if sys.version_info[0] == 3 else 1)'], { stdio: 'ignore' })
  if (probe.error || probe.status !== 0) continue
  const run = spawnSync(cmd, [...args, script], { cwd: root, stdio: 'inherit' })
  process.exit(run.status ?? 1)
}
console.error(
  'No se encontró Python 3 (probé python3, python y py -3).\n' +
  'Python solo se necesita para regenerar las páginas (npm run generate); no para npm run dev ni npm run build.\n' +
  'Instálalo desde https://www.python.org/downloads/ (marca «Add python.exe to PATH») y vuelve a abrir la terminal.'
)
process.exit(1)
