import {
  aboutCrew,
  accessHole,
  coverageCrew,
  excavation,
  excavatorBackground,
  jcb,
  pipeWork,
  trenching,
  vermeer,
} from './dropboxPhotos.js'

export const homeImages = {
  HERO_BACKGROUND: { src: vermeer, alt: '' },
  ABOUT_BACKGROUND: { src: excavatorBackground, alt: '' },
  ABOUT_CREW: { src: aboutCrew, alt: 'Supervisor reviewing a trench while crew members dig by hand' },
  BORING_SERVICE: { src: accessHole, alt: 'Utility access opening beside a brick wall and yellow caution tape' },
  DIRECTIONAL_BORING: { src: vermeer, alt: 'Vermeer D20x22 directional boring machine at a job site' },
  EXCAVATION: { src: excavation, alt: 'Rocky excavation beside a residential walkway' },
  UTILITY_TRENCHING: { src: trenching, alt: 'Open utility trench marked with yellow caution tape in a front yard' },
  UNDERGROUND_UTILITIES: { src: pipeWork, alt: 'White utility pipes secured with metal hangers beneath a slab' },
  RESIDENTIAL_TRENCHING: { src: trenching, alt: 'Utility trench and yellow caution tape in front of a house' },
  JCB_EQUIPMENT: { src: jcb, alt: 'JCB excavator and worker beside a stone retaining wall' },
  ABOUT_EQUIPMENT: { src: vermeer, alt: 'Side view of the Vermeer D20x22 directional boring machine' },
  COVERAGE_CREW: { src: coverageCrew, alt: 'Two crew members working beside a residential trench' },
}
