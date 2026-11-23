import crewTrenchingPhoto from '../assets/images/hero-jd-crew-wide.jpg'
import earthmovingPhoto from '../assets/images/hero-gravel-wide.webp'
import rockExcavationPhoto from '../assets/images/hero-quarry-wide.webp'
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
  {
    src: crewTrenchingPhoto,
    alt: 'Crew members digging a trench by hand beside a gas meter',
    title: 'Hand Trenching',
  },
  {
    src: earthmovingPhoto,
    alt: 'Tracked excavator loading soil into a dump truck at an open site',
    title: 'Earthmoving',
  },
  {
    src: rockExcavationPhoto,
    alt: 'Two tracked excavators with hydraulic breakers at a rocky site',
    title: 'Rock Excavation',
  },
  {
    src: 'https://jjtunneling.us/wp-content/uploads/2021/04/Waterlines-11.jpg',
    alt: 'White pipe and cleanout exposed in a trench beside a brick foundation',
    title: 'Pipe Access at a Foundation',
    caption: 'Reference photo by JJ Tunneling.',
  },
  {
    src: 'https://jjtunneling.us/wp-content/uploads/2021/04/Sewermlines.jpg',
    alt: 'Close-up of a sewer fitting exposed in an earthen excavation',
    title: 'Exposed Sewer Fitting',
    caption: 'Reference photo by JJ Tunneling.',
  },
  {
    src: 'https://jjtunneling.us/wp-content/uploads/2021/04/Slab-1.jpg',
    alt: 'Excavated opening under the slab at the edge of a house',
    title: 'Under-Slab Access Opening',
    caption: 'Reference photo by JJ Tunneling.',
  },
  {
    src: 'https://jjtunneling.us/wp-content/uploads/2021/04/Slab-5.jpg',
    alt: 'Two capped white pipe branches exposed in an opening beside a foundation',
    title: 'Plumbing Beneath a Slab',
    caption: 'Reference photo by JJ Tunneling.',
  },
]

const galleryPhotoOverrides = {
  DIRECTIONAL_BORING: {
    src: 'https://www.vermeer.com/getmedia/6d4996a2-6c52-4487-b369-1a449b81f06a/d20x22-s3-hdd-action?ext=.jpg&height=450&width=670',
    alt: 'Yellow Vermeer D20x22 S3 horizontal directional drill set up beside a paved lot',
    caption: 'Manufacturer photo by Vermeer.',
  },
}

const featuredPhotos = featuredProjects.map(({ title, slot }) => ({
  ...(galleryPhotoOverrides[slot] ?? homeImages[slot]),
  title,
}))
export const galleryPhotos = [...new Map([...featuredPhotos, ...projects].filter(({ src }) => src).map((photo) => [photo.src, photo])).values()]
