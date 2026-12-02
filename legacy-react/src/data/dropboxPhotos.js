const crewFolder = 'https://www.dropbox.com/scl/fo/h6zx7lzhv7wjxl553vso0/AMo2QDYqPBqgFjieCYUUEqo?rlkey=27zzhoz845uu3eo0dimog4lyp&raw=1'
const projectFolder = 'https://www.dropbox.com/scl/fo/916m0h2xs5khbh3gujydz/APKqTiR89cx9UzOZa3B6zzY?rlkey=2dl3az4v8rghol32hvmrvlj54&raw=1'

function photoUrl(folder, filename) {
  return `${folder}&preview=${encodeURIComponent(filename)}`
}

export const vermeer = photoUrl(projectFolder, 'Perforadora Vermeer y trabajador de seguridad.png')
export const jcb = photoUrl(projectFolder, 'Imagen de ChatGPT 25 nov 2026, 15_19_47.png')
export const aboutCrew = photoUrl(crewFolder, 'jd_excavations_slider_sin_hielera.webp')
export const excavatorBackground = photoUrl(projectFolder, 'fondo_excavadora_jd_excavations.webp')
export const trenching = photoUrl(projectFolder, 'WhatsApp Image 2026-11-19 at 12.38.38 PM (1).jpeg')
export const pipeWork = photoUrl(projectFolder, 'WhatsApp Image 2026-11-19 at 12.38.39 PM (1).jpeg')
export const excavation = photoUrl(projectFolder, 'WhatsApp Image 2026-11-19 at 12.38.42 PM (2).jpeg')
export const coverageCrew = photoUrl(projectFolder, 'WhatsApp Image 2026-11-19 at 12.38.45 PM (1).jpeg')
export const waterline = photoUrl(projectFolder, 'Waterlines-6.webp')
export const sewerExcavation = photoUrl(projectFolder, 'a1f49e07-8389-425e-a729-d43aebc7dffc-1.webp')
export const gasLines = photoUrl(projectFolder, 'Tunneling-to-expose-or-replace-any-utilities-services-under-the-slabdrivewayand-more.webp')
export const tunneling = photoUrl(projectFolder, 'c5a0f4be-2caa-452a-9d14-a7aa170fccd5-e1590448683293.jpg')
export const accessHole = photoUrl(projectFolder, '4b8306b1-beed-412e-8a72-8b9b4606ac05.webp')
export const pitExcavation = photoUrl(projectFolder, '0aa0a1e1-8cbb-4eee-bbc4-2745b56e3b6e.webp')
export const foundationAccess = photoUrl(projectFolder, 'WhatsApp Image 2026-11-19 at 12.38.38 PM (2).jpeg')
export const sewerFitting = photoUrl(projectFolder, 'WhatsApp Image 2026-11-19 at 12.38.42 PM.jpeg')
export const slabAccess = photoUrl(projectFolder, 'WhatsApp Image 2026-11-19 at 12.38.46 PM (1).jpeg')
export const slabPlumbing = photoUrl(projectFolder, 'WhatsApp Image 2026-11-19 at 12.38.41 PM (1).jpeg')
