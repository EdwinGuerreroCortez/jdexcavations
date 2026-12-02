import {
  waterline,
  sewerExcavation,
  gasLines,
  tunneling,
  accessHole,
  pitExcavation,
} from './dropboxPhotos.js'

export const utilityPhotos = {
  waterlineExposure: {
    src: waterline,
    alt: 'Exposed water pipe and fittings in an earthen trench',
  },
  sewerLines: {
    src: sewerExcavation,
    alt: 'Open trench alongside a backyard pool and concrete deck',
  },
  gasLines: {
    src: gasLines,
    alt: 'Several exposed utility lines crossing an underground excavation',
  },
  tunneling: {
    src: tunneling,
    alt: 'White pipe suspended from a metal hanger inside an excavated tunnel',
  },
  accessHoles: {
    src: accessHole,
    alt: 'Excavated access hole beside a brick wall, marked with yellow caution tape',
  },
  pits: {
    src: pitExcavation,
    alt: 'Excavation pit opening beneath a residential driveway',
  },
}
