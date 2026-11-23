import HomeMedia from '../components/common/HomeMedia.jsx'
import MobileIcon from '../components/ui/MobileIcon.jsx'
import { contact, services } from '../data/site.js'
import { utilityPhotos } from '../data/utilityPhotos.js'
import '../styles/services-page.css'

const servicePhotos = {
  boring: 'DIRECTIONAL_BORING',
  trenching: 'UTILITY_TRENCHING',
  excavation: 'EXCAVATION',
  pipe: 'UNDERGROUND_UTILITIES',
}

const excavationServices = [
  {
    id: 'waterline-exposure',
    name: 'Water Line Exposure',
    description: 'Excavate around existing water lines to provide access for inspection, repairs, or connections.',
    image: utilityPhotos.waterlineExposure.src,
  },
  {
    id: 'sewer-lines',
    name: 'Sewer Line Excavation',
    description: 'Expose buried sewer piping so damaged sections and connections can be reached for repair or replacement.',
    image: utilityPhotos.sewerLines.src,
  },
  {
    id: 'gas-lines',
    name: 'Gas Line Exposure',
    description: 'Provide excavation access to existing gas lines for work by the utility provider or a qualified gas contractor.',
    image: utilityPhotos.gasLines.src,
  },
  {
    id: 'tunneling',
    name: 'Tunneling',
    description: 'Excavate tunnels beneath existing structures to reach buried plumbing and other utilities.',
    image: utilityPhotos.tunneling.src,
  },
  {
    id: 'slab-access',
    name: 'Slab Access',
    description: 'Create an access point to reach pipes beneath a concrete slab for inspection or repair.',
    video: 'https://www.dropbox.com/scl/fi/702clz55s4yzd2s8i7ko7/Slab-acces.mp4?rlkey=icsnats9dtnqg7leeruuultbh&raw=1',
  },
  {
    id: 'access-holes',
    name: 'Access Holes',
    description: 'Excavate targeted openings to reach specific utility connections or sections of buried pipe.',
    image: utilityPhotos.accessHoles.src,
  },
  {
    id: 'pits',
    name: 'Pit Excavation',
    description: 'Excavate pits to provide working space at tunnel entry points and underground utility connections.',
    image: utilityPhotos.pits.src,
  },
]

const featuredServices = [
  ...services.filter(({ icon }) => servicePhotos[icon]).map(({ icon, name, description }) => ({
    id: icon,
    name,
    description,
    photo: servicePhotos[icon],
  })),
  ...excavationServices,
]
const supportingServices = services.filter(({ icon }) => !servicePhotos[icon])

export default function ServicesPage() {
  return (
    <main id="main-content" className="services-page" tabIndex={-1}>
      <section className="services-page-hero" aria-labelledby="service-page-title">
        <div className="services-page-backdrop" aria-hidden="true">
          <HomeMedia slot="HERO_BACKGROUND" priority />
        </div>
        <div className="container services-page-intro">
          <p className="eyebrow">{contact.area}</p>
          <h1 id="service-page-title">Excavation &amp;<br /><span>Underground Services</span></h1>
          <p className="services-page-lead">Construction and underground utility work for commercial, municipal, and infrastructure projects in the Dallas area.</p>
          <a className="button button--yellow" href={contact.whatsappHref} target="_blank" rel="noopener noreferrer">
            {contact.quoteLabel} <span className="button-arrow" aria-hidden="true">↗</span>
          </a>
        </div>
      </section>

      <section className="container services-page-catalog" aria-labelledby="featured-services-title">
        <h2 id="featured-services-title">Excavation and utility work</h2>
        <div className="service-catalog-grid">
          {featuredServices.map(({ id, name, description, photo, image, video }) => (
            <article className="service-catalog-card" id={`service-${id}`} key={id}>
              {photo && <HomeMedia className="service-catalog-photo" slot={photo} />}
              {image && (
                <img className="service-catalog-photo service-catalog-image" src={image} alt="" loading="lazy" decoding="async" />
              )}
              {video && (
                <video className="service-catalog-photo service-catalog-video" controls playsInline preload="metadata" aria-label={`${name} video`}>
                  <source src={video} type="video/mp4" />
                </video>
              )}
              <div className="service-catalog-copy">
                <h3>{name}</h3>
                <p>{description}</p>
              </div>
            </article>
          ))}
        </div>
      </section>

      <section className="services-page-support" aria-labelledby="supporting-services-title">
        <div className="container">
          <h2 id="supporting-services-title">Site and infrastructure services</h2>
          <ul className="service-support-list">
            {supportingServices.map(({ icon, name, description }) => (
              <li id={`service-${icon}`} key={icon}>
                <MobileIcon name="layers" />
                <div><h3>{name}</h3><p>{description}</p></div>
              </li>
            ))}
          </ul>
        </div>
      </section>
    </main>
  )
}
