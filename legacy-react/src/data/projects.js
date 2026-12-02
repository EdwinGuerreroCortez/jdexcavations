import { foundationAccess, sewerFitting, slabAccess, slabPlumbing } from './dropboxPhotos.js'
import { homeImages } from './homeImages.js'
import { utilityPhotos } from './utilityPhotos.js'

export const featuredProjects = [
  { title: 'Residential Trenching', slot: 'RESIDENTIAL_TRENCHING' },
  { title: 'Underground Utilities', slot: 'UNDERGROUND_UTILITIES' },
  { title: 'Directional Boring', slot: 'DIRECTIONAL_BORING' },
]

// Add one entry per photo with src, alt, title and an optional caption.
export const projects = [
  { ...utilityPhotos.waterlineExposure, title: 'Water Line Exposure' },
  { ...utilityPhotos.sewerLines, title: 'Sewer Line Excavation' },
  { ...utilityPhotos.gasLines, title: 'Gas Line Exposure' },
  { ...utilityPhotos.tunneling, title: 'Tunneling' },
  { ...utilityPhotos.accessHoles, title: 'Access Holes' },
  { ...utilityPhotos.pits, title: 'Pit Excavation' },
  { ...homeImages.COVERAGE_CREW, title: 'Hand Trenching' },
  { ...homeImages.JCB_EQUIPMENT, title: 'Earthmoving' },
  { ...homeImages.EXCAVATION, title: 'Rock Excavation' },
  {
    src: foundationAccess,
    alt: 'Excavated access opening below the wall of a house',
    title: 'Pipe Access at a Foundation',
  },
  {
    src: sewerFitting,
    alt: 'White pipe fittings and metal hangers in an earthen excavation',
    title: 'Exposed Sewer Fitting',
  },
  {
    src: slabAccess,
    alt: 'Square access opening excavated beside a concrete slab',
    title: 'Under-Slab Access Opening',
  },
  {
    src: slabPlumbing,
    alt: 'Exposed white plumbing running through an excavated space',
    title: 'Plumbing Beneath a Slab',
  },
]

const featuredPhotos = featuredProjects.map(({ title, slot }) => ({ ...homeImages[slot], title }))
export const galleryPhotos = [...new Map([...featuredPhotos, ...projects].filter(({ src }) => src).map((photo) => [photo.src, photo])).values()]
