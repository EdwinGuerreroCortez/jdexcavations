#!/usr/bin/env python3
"""Genera las páginas estáticas (incl. /about/, /contact/, /services/<slug>/, 404.html), robots.txt, sitemap.xml y favicon.ico en la raíz del repo. Uso: python3 build-src/build.py"""
import datetime, hashlib, html, json, os, re
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = ROOT
SITE = 'https://jdexcavations.com'
INDEX = True
PHONE_D, PHONE_T, WA = '469 251 6415', '+14692516415', '14692516415'
EMAIL = 'info@jdexcavations.com'
LASTMOD = '2026-12-22'

def ver(f):
    return hashlib.sha1(open(os.path.join(OUT, 'assets', f), 'rb').read()).hexdigest()[:10]

V_CSS, V_JS = ver('site.css'), ver('site.js')
COUNTIES = ['Dallas', 'Rockwall', 'Tarrant', 'Kaufman', 'Collin', 'Ellis', 'Denton', 'Johnson']
TYPES = ['Commercial', 'Municipal', 'Infrastructure', 'Underground Services', 'Site Preparation', 'Civil Construction']

_DIM_CACHE = {}
def img_dims(rel_path, default=(1600, 1000)):
    if rel_path not in _DIM_CACHE:
        full = os.path.join(OUT, 'assets', 'img', rel_path)
        if os.path.exists(full):
            with Image.open(full) as im:
                _DIM_CACHE[rel_path] = im.size
        else:
            _DIM_CACHE[rel_path] = default
    return _DIM_CACHE[rel_path]

def img(name, alt, cls='', sizes='(min-width: 900px) 50vw, 100vw', eager=False, w=None, h=None, thumb=True):
    has_400 = thumb and os.path.exists(os.path.join(OUT, 'assets', 'img', f'{name}-400.webp'))
    small = f'/assets/img/{name}-400.webp 400w, ' if has_400 else ''
    dw, dh = img_dims(f'{name}-800.webp')
    iw = w if w is not None else dw
    ih = h if h is not None else dh
    prio = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c_attr = f' class="{cls}"' if cls else ''
    return (
        f'<img src="/assets/img/{name}-800.webp" '
        f'srcset="{small}/assets/img/{name}-800.webp 800w, /assets/img/{name}-1600.webp 1600w" '
        f'sizes="{sizes}" alt="{html.escape(alt)}" width="{iw}" height="{ih}" {prio} decoding="async"{c_attr}>'
    )

def phero_img(name):
    iw, ih = img_dims(f'{name}-1600.webp')
    return (
        f'<img src="/assets/img/{name}-800.webp" '
        f'srcset="/assets/img/{name}-800.webp 800w, /assets/img/{name}-1600.webp 1600w" '
        f'sizes="100vw" alt="" aria-hidden="true" width="{iw}" height="{ih}" fetchpriority="high" decoding="async">'
    )

I = {k: f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{v}</svg>' for k, v in {
 'phone': '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
 'wa': '<path d="M3 21l1.7-5.1A8.5 8.5 0 1 1 8 19.6z"/><path d="M9 9.5c.3 2 2.5 4.2 4.5 4.5l1.2-1.2 2 1-.4 1.4c-3 .6-8-4.4-7.4-7.4l1.4-.4 1 2z"/>',
 'arrow': '<path d="M7 17L17 7M8 7h9v9"/>',
 'pin': '<path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>',
 'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
 'sun': '<circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M5 19l1.5-1.5m11-11L19 5"/>',
 'quote': '<path d="M4 4h16v12H8l-4 4z"/><path d="M8 9h8M8 12h5"/>',
}.items()}

OG_ALT = 'JD Excavation crew and equipment at an excavation job site in Dallas, Texas'

def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')

CORE = [
    ('Directional Boring', 'Create underground utility paths with minimal surface disruption.', 'vermeer', 'Vermeer D20x22 directional boring machine at a job site', '/services/directional-boring/'),
    ('Trenching', 'Cut trenches for utility lines, drainage and underground installations.', 'trench-front-yard', 'Open utility trench marked with yellow caution tape in a front yard', '/services/utility-trenching/'),
    ('Excavation', 'Move earth and prepare sites for commercial and infrastructure work.', 'rock-excavation', 'Rocky excavation beside a residential walkway', '/services/excavation/'),
    ('Pipe Rehabilitation', 'Repair or upgrade underground pipes to restore reliable flow.', 'pipes-under-slab', 'White utility pipes secured with metal hangers beneath a slab', '/services/pipe-rehabilitation-repairs/'),
]

UTIL = [
    ('Directional Boring', 'Create underground paths for utilities with limited surface disruption.', 'vermeer'),
    ('Utility Trenching', 'Cut trenches for utility lines, drainage and other underground installations.', 'trench-front-yard'),
    ('Excavation', 'Remove earth and prepare work areas for commercial and infrastructure construction.', 'jcb-trench'),
    ('Pipe Rehabilitation & Repairs', 'Repair and rehabilitate existing underground piping.', 'pipes-under-slab'),
    ('Water Line Exposure', 'Excavate around existing water lines to provide access for inspection, repairs, or connections.', 'waterline'),
    ('Sewer Line Excavation', 'Expose buried sewer piping so damaged sections and connections can be reached for repair or replacement.', 'sewer-fitting'),
    ('Gas Line Exposure', 'Provide excavation access to existing gas lines for work by the utility provider or a qualified gas contractor.', 'tunnel-utilities'),
    ('Tunneling', 'Excavate tunnels beneath existing structures to reach buried plumbing and other utilities.', 'tunnel-pipe'),
    ('Slab Access', 'Create an access point to reach pipes beneath a concrete slab for inspection or repair.', 'slab-opening'),
    ('Access Holes', 'Excavate targeted openings to reach specific utility connections or sections of buried pipe.', 'access-brick'),
    ('Pit Excavation', 'Excavate pits to provide working space at tunnel entry points and underground utility connections.', 'pit-driveway'),
]

SITE_SVC = [
    ('Site Preparation', 'Prepare and shape the site for the next phase of construction.', 'jcb-sunset'),
    ('Foundation Work', 'Prepare foundation excavations and subgrades for construction.', 'access-house-wall'),
    ('Grading', 'Shape and level ground to meet grade and drainage requirements.', 'trench-pool'),
    ('Water Infrastructure', 'Support underground construction for water lines and related infrastructure.', 'plumbing-excavated'),
]

SERVICES_ALL = UTIL + SITE_SVC
SVC_BY_SLUG = {slug(t): (t, d, i) for t, d, i in SERVICES_ALL}

# Detailed SEO content for each of the 15 dedicated local service landing pages (grounded strictly in verified repo details)
SERVICE_DETAILS = {
    'directional-boring': {
        'title': 'Directional Boring Services in Dallas, TX | JD Excavation',
        'desc': 'Horizontal directional boring in Dallas, TX with Vermeer D20X22 equipment. Low-impact underground utility paths across 8 DFW counties. Call 469 251 6415.',
        'h1': 'Directional Boring in <span class="hl">Dallas, TX</span>',
        'alt': 'Vermeer D20x22 directional boring machine staged at a Dallas job site',
        'lead': 'Create underground paths for utilities across driveways, sidewalks, and commercial sites with minimal surface disruption.',
        'p1': 'JD Excavation performs horizontal directional drilling (HDD) across Dallas and surrounding North Texas counties using our Vermeer D20X22 directional boring machine. Directional boring allows utility conduits and piping to pass beneath finished surfaces without open-cut trenching across pavement or landscaping.',
        'p2': 'Our field crews plan each bore path for safety and accuracy, coordinating entry and exit pits with commercial, municipal, and underground utility schedules throughout the DFW metroplex.',
        'bullets': [
            'Vermeer D20X22 horizontal directional drilling for low-impact utility installation',
            'Underground routing beneath driveways, walkways, roadways, and landscaped areas',
            'Entry and exit pit excavation coordinated on the same job site',
            'Commercial, municipal, infrastructure, and underground utility projects across 8 DFW counties',
        ],
        'related': ['utility-trenching', 'pit-excavation', 'water-infrastructure'],
    },
    'utility-trenching': {
        'title': 'Utility Trenching Services in Dallas, TX | JD Excavation',
        'desc': 'Utility trenching in Dallas, TX for water, sewer, conduit, and drainage lines. Safe, clean trench excavation across 8 DFW counties. Call 469 251 6415.',
        'h1': 'Utility Trenching in <span class="hl">Dallas, TX</span>',
        'alt': 'Open utility trench marked with yellow caution tape in a Dallas front yard',
        'lead': 'Cut clean, accurate trenches for utility lines, drainage, conduit, and underground installations across Dallas and DFW.',
        'p1': 'JD Excavation cuts utility trenches for commercial, municipal, and residential properties throughout Dallas County and surrounding areas. Whether a site calls for JCB excavator trenching or careful hand digging around existing lines, our crews keep the work zone marked, organized, and safe.',
        'p2': 'We coordinate trench depth, spoil management, and site cleanup so plumbers, electricians, and utility contractors can install or inspect underground lines without delay.',
        'bullets': [
            'Machine trenching with JCB excavators and precision hand trenching near existing utilities',
            'Trenches for water lines, sewer piping, electrical conduit, and site drainage',
            'Marked, safety-fenced work zones with clean backfill and site restoration',
            'Service across Dallas, Collin, Tarrant, Denton, Rockwall, Kaufman, Ellis, and Johnson counties',
        ],
        'related': ['directional-boring', 'sewer-line-excavation', 'water-line-exposure'],
    },
    'excavation': {
        'title': 'Excavation Contractors in Dallas, TX | JD Excavation',
        'desc': 'Reliable excavation services in Dallas, TX for commercial, municipal, and civil construction projects. Equipped crews across 8 DFW counties: 469 251 6415.',
        'h1': 'Excavation Services in <span class="hl">Dallas, TX</span>',
        'alt': 'JCB excavator and crew member working beside a stone retaining wall in Dallas',
        'lead': 'Move earth, clear rock, and prepare work areas for commercial, municipal, and civil infrastructure projects.',
        'p1': 'JD Excavation delivers dependable earthmoving and excavation services across Dallas, Texas. From tight residential walkways and rocky soil to commercial and infrastructure sites, our crews arrive equipped with JCB excavators and hand-digging gear matched to site access.',
        'p2': 'Every excavation is planned around safety, efficiency, and schedule commitment so the next trade can step onto a clean, properly prepared work area.',
        'bullets': [
            'Commercial, municipal, civil construction, and infrastructure earthmoving',
            'JCB excavator operations plus controlled excavation in tight or rocky areas',
            'Utility-aware digging and organized spoil handling on active job sites',
            'Free, no-cost project estimates across Dallas and 7 surrounding counties',
        ],
        'related': ['site-preparation', 'foundation-work', 'grading'],
    },
    'pipe-rehabilitation-repairs': {
        'title': 'Pipe Rehabilitation & Repairs in Dallas, TX | JD Excavation',
        'desc': 'Underground pipe rehabilitation and repair excavation in Dallas, TX. Reach buried water and sewer lines safely across 8 DFW counties. Call 469 251 6415.',
        'h1': 'Pipe Rehabilitation &amp; Repairs in <span class="hl">Dallas, TX</span>',
        'alt': 'White underground utility pipes supported with metal hangers beneath a concrete slab',
        'lead': 'Expose, repair, and rehabilitate existing underground piping to restore reliable flow beneath yards and concrete slabs.',
        'p1': 'When buried plumbing or utility lines fail, JD Excavation creates safe, clean excavation access so damaged pipe sections can be repaired, replaced, or rehabilitated efficiently. Our crews work beneath slabs, along foundations, and across open yards throughout Dallas, TX.',
        'p2': 'We keep the surrounding structure protected and coordinate closely with plumbing and utility teams so underground lines are restored with minimal disruption.',
        'bullets': [
            'Targeted excavation and under-slab access for underground pipe rehabilitation',
            'Clean exposure of damaged pipe sections, fittings, and hangers',
            'Support for commercial, residential, and municipal underground piping repairs',
            'Careful backfill and job-site cleanup once repairs are complete',
        ],
        'related': ['tunneling', 'slab-access', 'sewer-line-excavation'],
    },
    'water-line-exposure': {
        'title': 'Water Line Exposure in Dallas, TX | JD Excavation',
        'desc': 'Careful water line exposure and excavation in Dallas, TX for inspection, repair, or new connections across 8 DFW counties. Free estimates: 469 251 6415.',
        'h1': 'Water Line Exposure in <span class="hl">Dallas, TX</span>',
        'alt': 'Exposed water pipe and fittings inside an earthen trench in Dallas, TX',
        'lead': 'Excavate cleanly around existing water lines to provide safe access for inspection, leak repair, or utility connections.',
        'p1': 'JD Excavation exposes buried water lines across Dallas and surrounding North Texas counties using controlled digging techniques that protect existing piping and fittings. Our crews open clear working room around the line so technicians can inspect, repair, or tie in safely.',
        'p2': 'Whether the water line runs through a front yard, beneath a walkway, or across a commercial property, we keep the dig safe, marked, and ready for inspection.',
        'bullets': [
            'Careful excavation around active and damaged underground water lines',
            'Clear working space for leak inspection, pipe repair, or tie-in connections',
            'Combined machine and hand-digging methods to protect nearby utilities',
            'Serving Dallas, Tarrant, Collin, Denton, Rockwall, Kaufman, Ellis, and Johnson counties',
        ],
        'related': ['water-infrastructure', 'utility-trenching', 'access-holes'],
    },
    'sewer-line-excavation': {
        'title': 'Sewer Line Excavation in Dallas, TX | JD Excavation',
        'desc': 'Sewer line excavation in Dallas, TX to expose buried sewer piping and fittings for repair or replacement across 8 DFW counties. Free quotes: 469 251 6415.',
        'h1': 'Sewer Line Excavation in <span class="hl">Dallas, TX</span>',
        'alt': 'Exposed white sewer pipe fittings and metal hangers inside an earthen excavation',
        'lead': 'Expose buried sewer piping so damaged sections, cleanouts, and connections can be reached for repair or replacement.',
        'p1': 'JD Excavation performs sewer line excavation for residential and commercial properties across Dallas, TX. We open safe trenches and under-slab tunnels to expose broken sewer lines, misaligned joints, and buried fittings without unnecessary damage to surrounding hardscape.',
        'p2': 'Our crews maintain clean, safety-marked work zones and restore the ground cleanly once plumbing repairs and inspections are finished.',
        'bullets': [
            'Open-trench and under-slab excavation to expose buried sewer piping',
            'Access for damaged pipe sections, fittings, cleanouts, and line replacements',
            'Safety netting, caution tape, and organized spoil management on site',
            'Fast scheduling and free estimates across 8 Dallas-Fort Worth counties',
        ],
        'related': ['pipe-rehabilitation-repairs', 'tunneling', 'utility-trenching'],
    },
    'gas-line-exposure': {
        'title': 'Gas Line Exposure Services in Dallas, TX | JD Excavation',
        'desc': 'Careful excavation access for existing gas lines in Dallas, TX so utility providers or qualified gas contractors can work safely. Call 469 251 6415.',
        'h1': 'Gas Line Exposure in <span class="hl">Dallas, TX</span>',
        'alt': 'Multiple exposed underground utility lines crossing a careful excavation',
        'lead': 'Provide careful excavation access to existing gas lines for work by the utility provider or a qualified gas contractor.',
        'p1': 'Working around underground gas piping requires patience, discipline, and strict attention to safety. JD Excavation provides controlled excavation access around existing gas lines across Dallas and DFW so the utility provider or a licensed, qualified gas contractor can perform inspections, repairs, or tie-ins safely.',
        'p2': 'Our field crews dig carefully around congested utility corridors, keeping the excavation stable, clearly marked, and ready for utility personnel.',
        'bullets': [
            'Safety-focused excavation access around existing buried gas lines',
            'Prepared work space for utility providers and qualified gas contractors',
            'Careful hand excavation in congested underground utility corridors',
            'Available across Dallas County and 7 surrounding North Texas counties',
        ],
        'related': ['access-holes', 'utility-trenching', 'water-line-exposure'],
    },
    'tunneling': {
        'title': 'Under-Slab Tunneling in Dallas, TX | JD Excavation',
        'desc': 'Under-slab tunneling in Dallas, TX to reach buried plumbing and utilities beneath homes and buildings without breaking interior floors. Call 469 251 6415.',
        'h1': 'Under-Slab Tunneling in <span class="hl">Dallas, TX</span>',
        'alt': 'White pipe suspended from a metal hanger inside an excavated under-slab tunnel',
        'lead': 'Excavate tunnels beneath existing structures to reach buried plumbing and utilities — without tearing up the floor above.',
        'p1': 'JD Excavation specializes in under-slab tunneling across Dallas and the DFW area. When plumbing or utility lines run beneath a concrete foundation, tunneling from an exterior access pit lets crews reach the pipe cleanly while keeping interior flooring, tile, and rooms intact.',
        'p2': 'We combine pit excavation, clean tunnel routing, and organized site protection so plumbers and inspectors have safe, clear access under the structure.',
        'bullets': [
            'Exterior entry pit and under-slab tunnel excavation beneath existing structures',
            'Preserve interior floors, tile, and finished rooms while reaching buried pipes',
            'Clear access for plumbing inspection, pipe repair, and sewer line replacement',
            'Clean backfill and compaction after underground work is completed',
        ],
        'related': ['slab-access', 'pit-excavation', 'pipe-rehabilitation-repairs'],
    },
    'slab-access': {
        'title': 'Slab Access Excavation in Dallas, TX | JD Excavation',
        'desc': 'Concrete slab access openings in Dallas, TX to reach buried plumbing beneath slabs for inspection or repair. Serving 8 DFW counties. Call 469 251 6415.',
        'h1': 'Slab Access Excavation in <span class="hl">Dallas, TX</span>',
        'alt': 'Square access opening excavated beside a concrete slab in Dallas, TX',
        'lead': 'Create a clean, targeted access point to reach pipes beneath a concrete slab for inspection, repair, or replacement.',
        'p1': 'When buried utilities beneath a concrete slab need immediate access, JD Excavation creates precise slab access openings beside or beneath the foundation. Our Dallas crews focus on clean edges, protected surroundings, and safe working space for plumbing and utility repairs.',
        'p2': 'From residential patios and foundations to commercial concrete floors, we handle the excavation cleanly and help prepare the opening for restoration.',
        'bullets': [
            'Targeted access points to reach plumbing and utilities beneath concrete slabs',
            'Clean perimeter excavation beside brick walls, patios, and foundations',
            'Paired with under-slab tunneling when extended pipe runs need exposure',
            'Serving residential and commercial properties across Dallas and DFW',
        ],
        'related': ['tunneling', 'access-holes', 'pipe-rehabilitation-repairs'],
    },
    'access-holes': {
        'title': 'Utility Access Holes in Dallas, TX | JD Excavation',
        'desc': 'Targeted access hole excavation in Dallas, TX to reach specific utility connections or buried pipe sections safely. Serving 8 DFW counties: 469 251 6415.',
        'h1': 'Utility Access Holes in <span class="hl">Dallas, TX</span>',
        'alt': 'Excavated access hole beside a brick wall marked with yellow caution tape',
        'lead': 'Excavate targeted openings to reach specific utility connections, valves, or sections of buried pipe with minimal disruption.',
        'p1': 'Not every underground repair requires a full-length trench. JD Excavation digs targeted access holes across Dallas, TX to expose exact pipe joints, utility connections, or foundation penetrations while keeping the surrounding yard and structures undisturbed.',
        'p2': 'Every opening is marked with safety barriers and excavated cleanly so contractors can complete inspections or repairs quickly.',
        'bullets': [
            'Precision openings for specific utility connections, fittings, and pipe repairs',
            'Minimal surface footprint beside walls, walkways, and landscaping',
            'Careful hand excavation around existing underground lines',
            'Safety-marked openings with clean backfill when work wraps up',
        ],
        'related': ['slab-access', 'pit-excavation', 'water-line-exposure'],
    },
    'pit-excavation': {
        'title': 'Pit Excavation Services in Dallas, TX | JD Excavation',
        'desc': 'Pit excavation in Dallas, TX for tunnel entry points, directional boring launch pits, and underground utility connections. Free quotes: 469 251 6415.',
        'h1': 'Pit Excavation in <span class="hl">Dallas, TX</span>',
        'alt': 'Excavation pit opening beneath a residential driveway in Dallas, TX',
        'lead': 'Excavate clean, safe pits to provide working space at tunnel entry points, boring setups, and underground utility connections.',
        'p1': 'JD Excavation digs entry pits, boring launch and receiving pits, and utility connection pits throughout Dallas and surrounding counties. Properly sized pits give crews and equipment safe working room for under-slab tunneling, directional boring, and buried pipe tie-ins.',
        'p2': 'We plan pit placement carefully around driveways, structures, and adjacent utilities, keeping the site protected from start to finish.',
        'bullets': [
            'Tunnel entry pits for under-slab plumbing and utility access',
            'Launch and receiving pits for Vermeer directional boring runs',
            'Working pits for underground utility connections and pipe junctions',
            'Safe, clearly marked work zones across 8 Dallas-Fort Worth counties',
        ],
        'related': ['tunneling', 'directional-boring', 'access-holes'],
    },
    'site-preparation': {
        'title': 'Site Preparation Services in Dallas, TX | JD Excavation',
        'desc': 'Site preparation and earthmoving in Dallas, TX for commercial, municipal, and civil construction projects across 8 DFW counties. Free quotes: 469 251 6415.',
        'h1': 'Site Preparation in <span class="hl">Dallas, TX</span>',
        'alt': 'JCB excavator working on site preparation at sunset in Dallas, Texas',
        'lead': 'Prepare, clear, and shape your construction site so the next phase of commercial or infrastructure work starts on schedule.',
        'p1': 'JD Excavation provides site preparation services across Dallas and North Texas for commercial, municipal, and civil construction projects. Our crews use JCB excavators and earthmoving equipment to shape work areas, clear soil and rock, and prepare the ground for utilities and foundations.',
        'p2': 'We coordinate closely with general contractors and site supervisors so earthwork stays aligned with your construction sequence.',
        'bullets': [
            'Earthmoving and site shaping for commercial and municipal construction',
            'JCB excavator crews equipped for active construction and infrastructure sites',
            'Coordinated prep for underground utilities, foundations, and grading',
            'Reliable scheduling and free quotes across Dallas and 7 surrounding counties',
        ],
        'related': ['excavation', 'grading', 'foundation-work'],
    },
    'foundation-work': {
        'title': 'Foundation Excavation in Dallas, TX | JD Excavation',
        'desc': 'Foundation excavation and subgrade preparation in Dallas, TX for commercial and civil construction across 8 DFW counties. Free quotes: 469 251 6415.',
        'h1': 'Foundation Excavation in <span class="hl">Dallas, TX</span>',
        'alt': 'Excavated foundation access opening below the exterior wall of a building',
        'lead': 'Prepare foundation excavations, subgrades, and perimeter access openings with accuracy and site discipline.',
        'p1': 'JD Excavation prepares foundation excavations and subgrades for construction projects across Dallas, Texas. From initial foundation digging to targeted perimeter openings beneath existing walls, our crews work cleanly to meet project layout and depth requirements.',
        'p2': 'Safety and precision guide every dig so concrete, structural, and underground utility teams can move forward without rework.',
        'bullets': [
            'Foundation excavations and subgrade preparation for new construction',
            'Controlled perimeter digging near existing walls and structures',
            'Coordinated underground utility and plumbing access beneath foundations',
            'Serving commercial, municipal, and civil sites across 8 DFW counties',
        ],
        'related': ['site-preparation', 'excavation', 'slab-access'],
    },
    'grading': {
        'title': 'Site Grading Services in Dallas, TX | JD Excavation',
        'desc': 'Land and site grading in Dallas, TX to shape and level ground for grade and drainage requirements across 8 DFW counties. Free quotes: 469 251 6415.',
        'h1': 'Site Grading in <span class="hl">Dallas, TX</span>',
        'alt': 'Open trench and graded work area alongside a concrete deck in Dallas, TX',
        'lead': 'Shape and level ground across commercial and residential sites to meet grade, surface, and drainage requirements.',
        'p1': 'Proper grading protects structures, pavement, and underground utilities from water pooling and erosion. JD Excavation provides site grading across Dallas and surrounding North Texas counties to shape and level ground for construction and drainage flow.',
        'p2': 'Our crews combine grading with excavation, trenching, and site preparation so your project moves cleanly from rough earthwork to finish-ready ground.',
        'bullets': [
            'Ground shaping and leveling to meet project grade and drainage targets',
            'Coordinated earthmoving for commercial, municipal, and civil sites',
            'Surface preparation ahead of utilities, concrete, or landscaping phases',
            'Free on-site and remote estimates across Dallas and surrounding counties',
        ],
        'related': ['site-preparation', 'excavation', 'utility-trenching'],
    },
    'water-infrastructure': {
        'title': 'Water Infrastructure Services in Dallas, TX | JD Excavation',
        'desc': 'Underground water infrastructure excavation in Dallas, TX for commercial and municipal water lines across 8 DFW counties. Free quotes: 469 251 6415.',
        'h1': 'Water Infrastructure in <span class="hl">Dallas, TX</span>',
        'alt': 'Exposed white water and plumbing lines inside an underground excavation',
        'lead': 'Support underground construction for water lines, utility corridors, and related commercial or municipal infrastructure.',
        'p1': 'JD Excavation supports underground water infrastructure projects throughout Dallas and surrounding North Texas counties. Our crews handle trenching, directional boring, line exposure, and pit excavation for water mains, service lines, and commercial site piping.',
        'p2': 'Equipped with JCB excavators and our Vermeer D20X22 directional drill, we deliver safe, efficient underground construction tailored to municipal and commercial standards.',
        'bullets': [
            'Underground excavation and trenching for water lines and related infrastructure',
            'Directional boring options where surface crossings must remain undisturbed',
            'Line exposure and pit excavation for connections, valves, and tie-ins',
            'Serving commercial, municipal, and civil projects across 8 DFW counties',
        ],
        'related': ['water-line-exposure', 'directional-boring', 'utility-trenching'],
    },
}

TICKER = ''.join(f'<span>{s[0]}</span><i>●</i>' for s in SERVICES_ALL)

GALLERY = [
    ('Residential Trenching', 'trench-front-yard', 'Utility trench and yellow caution tape in front of a house', 'trenching'),
    ('Underground Utilities', 'pipes-under-slab', 'White utility pipes secured with metal hangers beneath a slab', 'utilities'),
    ('Directional Boring', 'vermeer', 'Vermeer D20x22 directional boring machine at a job site', 'equipment'),
    ('Water Line Exposure', 'waterline', 'Exposed water pipe and fittings in an earthen trench', 'utilities'),
    ('Sewer Line Excavation', 'trench-pool', 'Open trench alongside a backyard pool and concrete deck', 'trenching'),
    ('Gas Line Exposure', 'tunnel-utilities', 'Several exposed utility lines crossing an underground excavation', 'utilities'),
    ('Tunneling', 'tunnel-pipe', 'White pipe suspended from a metal hanger inside an excavated tunnel', 'tunneling'),
    ('Access Holes', 'access-brick', 'Excavated access hole beside a brick wall, marked with yellow caution tape', 'tunneling'),
    ('Pit Excavation', 'pit-driveway', 'Excavation pit opening beneath a residential driveway', 'tunneling'),
    ('Hand Trenching', 'crew-trench', 'Two crew members working beside a residential trench', 'trenching'),
    ('Earthmoving', 'jcb-trench', 'JCB excavator and worker beside a stone retaining wall', 'equipment'),
    ('Rock Excavation', 'rock-excavation', 'Rocky excavation beside a residential walkway', 'trenching'),
    ('Pipe Access at a Foundation', 'access-house-wall', 'Excavated access opening below the wall of a house', 'tunneling'),
    ('Exposed Sewer Fitting', 'sewer-fitting', 'White pipe fittings and metal hangers in an earthen excavation', 'utilities'),
    ('Under-Slab Access Opening', 'slab-opening', 'Square access opening excavated beside a concrete slab', 'tunneling'),
    ('Plumbing Beneath a Slab', 'plumbing-excavated', 'Exposed white plumbing running through an excavated space', 'utilities'),
]

# Trabajos recientes (dic 2026): fotos y videos enlazados directamente desde la carpeta compartida de Dropbox del cliente.
DBX = 'https://www.dropbox.com/scl/fo/oyhaokmmja1j2g55g8eww/AD6A43brCnrXoLUOWhkWYJ8?rlkey=6xheruix298rofws4l93zinmv&raw=1&preview='
RECENT = [
    ('v', 'WhatsApp%20Video%202026-12-09%20at%209.52.05%20AM.mp4', 'Trenching Along a Fence Line', 'Video of a fresh utility trench dug through a lawn along a backyard fence', 'trenching', 576, 1024),
    ('i', 'WhatsApp%20Image%202026-12-09%20at%209.52.11%20AM.jpeg', 'Front Yard Utility Trench', 'Utility trench across a front yard, fenced off with orange safety netting and caution tape', 'trenching', 1024, 768),
    ('i', 'WhatsApp%20Image%202026-12-09%20at%209.52.16%20AM.jpeg', 'Protected Trench Work Zone', 'Open trench and excavated soil in a residential yard with orange safety fencing and pipe sections', 'trenching', 1024, 768),
    ('v', 'WhatsApp%20Video%202026-12-09%20at%2010.02.11%20AM.mp4', 'Front Yard Excavation', 'Video walkthrough of an excavation job in the front yard of a single-story home', 'trenching', 576, 1024),
    ('v', 'WhatsApp%20Video%202026-12-09%20at%2010.02.22%20AM.mp4', 'Commercial Site Excavation', 'Video of a skid steer working behind orange safety fencing at a commercial building', 'equipment', 576, 1024),
    ('i', 'WhatsApp%20Image%202026-12-09%20at%2010.01.53%20AM.jpeg', 'Slab Access Cut', 'Square access opening cut into a concrete patio slab beside a brick wall', 'tunneling', 768, 1024),
    ('i', 'WhatsApp%20Image%202026-12-09%20at%2010.02.18%20AM.jpeg', 'Trench Beside an Apartment Building', 'Narrow trench along an apartment building walkway, covered with black plastic and orange safety netting', 'trenching', 768, 1024),
    ('i', 'WhatsApp%20Image%202026-12-09%20at%2010.01.54%20AM.jpeg', 'Slab Restoration', 'Freshly patched concrete slab with pipe cleanout caps beside a brick column', 'tunneling', 768, 1024),
    ('i', 'WhatsApp%20Image%202026-12-09%20at%2010.01.58%20AM.jpeg', 'Under-Slab Plumbing Trench', 'White PVC plumbing installed in a trench cut through a commercial concrete floor', 'utilities', 768, 1024),
    ('i', 'WhatsApp%20Image%202026-12-09%20at%2010.02.17%20AM.jpeg', 'Apartment Utility Excavation', 'Excavated soil covered with black plastic beside an apartment building entrance', 'trenching', 1024, 768),
    ('i', 'WhatsApp%20Image%202026-12-09%20at%209.52.16%20AM%20%281%29.jpeg', 'Sewer Line Trench', 'Deep trench running across a front yard toward a brick house, with caution tape and a plywood cover', 'trenching', 768, 1024),
    ('i', 'WhatsApp%20Image%202026-12-09%20at%209.52.16%20AM%20%283%29.jpeg', 'Interior Slab Trenching', 'Worker inside a building where several trenches have been cut through the concrete floor around PVC pipe stubs', 'utilities', 768, 1024),
    ('i', 'WhatsApp%20Image%202026-12-09%20at%209.52.16%20AM%20%282%29.jpeg', 'Trench to the House', 'Long open trench leading to the front door of a brick home, marked with caution tape', 'trenching', 768, 1024),
    ('i', 'WhatsApp%20Image%202026-12-09%20at%209.52.16%20AM%20%284%29.jpeg', 'Pipe Laid in a Trench', 'White pipe laid at the bottom of a narrow trench through a lawn', 'utilities', 768, 1024),
    ('i', 'WhatsApp%20Image%202026-12-09%20at%209.52.16%20AM%20%285%29.jpeg', 'Yard Line Replacement', 'Open trench with exposed white pipe next to a sidewalk, marked with caution tape', 'utilities', 768, 1024),
    ('i', 'WhatsApp%20Image%202026-12-09%20at%209.52.16%20AM%20%287%29.jpeg', 'Conduit Trench', 'Narrow trench with gray pipe running through a residential yard next to a sidewalk', 'utilities', 576, 1024),
    ('i', 'WhatsApp%20Image%202026-12-09%20at%2010.02.17%20AM%20%281%29.jpeg', 'Apartment Walkway Trench', 'Trench along an apartment complex walkway, marked with yellow caution tape', 'trenching', 768, 1024),
]

def head(title, desc, path, og='og.jpg', robots=None, lcp=None, page_type='WebPage', crumbs=None, extra_graph=None):
    url = SITE + path
    noindex = (robots or '').startswith('noindex')
    robots_c = robots if robots is not None else ('index,follow' if INDEX else 'noindex,nofollow')
    lcp_link = (
        f'<link rel="preload" as="image" href="/assets/img/{lcp}-800.webp" '
        f'imagesrcset="/assets/img/{lcp}-800.webp 800w, /assets/img/{lcp}-1600.webp 1600w" '
        f'imagesizes="100vw" fetchpriority="high">\n'
    ) if lcp else ''
    area_served = [{"@type": "AdministrativeArea", "name": f"{c} County, TX"} for c in COUNTIES]
    biz = {
        "@type": "GeneralContractor",
        "@id": SITE + '/#business',
        "name": "JD Excavation",
        "description": "Excavation, tunneling and underground utility services in Dallas, Texas.",
        "url": SITE + '/',
        "telephone": PHONE_T,
        "email": EMAIL,
        "image": SITE + '/assets/img/og.jpg',
        "logo": SITE + '/assets/img/logo.png',
        "address": {"@type": "PostalAddress", "addressLocality": "Dallas", "addressRegion": "TX", "addressCountry": "US"},
        "geo": {"@type": "GeoCoordinates", "latitude": 32.7767, "longitude": -96.797},
        "areaServed": area_served,
        "sameAs": ["https://www.jdtunneling.com"],
        "hasOfferCatalog": {
            "@type": "OfferCatalog",
            "name": "Excavation services",
            "itemListElement": [
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s[0], "url": f"{SITE}/services/{slug(s[0])}/"}}
                for s in SERVICES_ALL
            ],
        },
    }
    graph = [
        biz,
        {"@type": "WebSite", "@id": SITE + '/#website', "url": SITE + '/', "name": "JD Excavation", "inLanguage": "en-US", "publisher": {"@id": SITE + '/#business'}},
    ]
    if not noindex:
        graph.append({
            "@type": page_type,
            "@id": url + '#webpage',
            "url": url,
            "name": title,
            "description": desc,
            "inLanguage": "en-US",
            "isPartOf": {"@id": SITE + '/#website'},
            "about": {"@id": SITE + '/#business'},
            "primaryImageOfPage": SITE + '/assets/img/' + og,
        })
    if crumbs:
        graph.append({
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": idx + 1, "name": name, "item": SITE + cpath}
                for idx, (name, cpath) in enumerate(crumbs)
            ],
        })
    if extra_graph:
        graph.extend(extra_graph)
    ld = {"@context": "https://schema.org", "@graph": graph}
    canonical = '' if noindex else f'<link rel="canonical" href="{url}">\n'
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<!-- Google Tag Manager --><script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','GTM-599JSR5J');</script><!-- End Google Tag Manager -->
<script>document.documentElement.classList.add('js');if(!matchMedia('(prefers-reduced-motion: reduce)').matches){{document.documentElement.classList.add('anim');setTimeout(function(){{if(!window.__mo)document.documentElement.classList.remove('anim')}},2500)}}</script>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="robots" content="{robots_c}">
<meta name="google-site-verification" content="BkmHkG7fAfWDZcsc489bnefEAjJFgkm8YVbJFnldvhI" />
{canonical}<meta name="theme-color" content="#0f1012">
<script>try{{if(localStorage.getItem('jd-theme')==='light'){{document.documentElement.dataset.theme='light';document.querySelector('meta[name="theme-color"]').content='#f9fafb'}}}}catch{{}}</script>
<meta property="og:type" content="website"><meta property="og:site_name" content="JD Excavation"><meta property="og:locale" content="en_US">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/assets/img/{og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{OG_ALT}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{html.escape(title)}"><meta name="twitter:description" content="{html.escape(desc)}"><meta name="twitter:image" content="{SITE}/assets/img/{og}"><meta name="twitter:image:alt" content="{OG_ALT}">
<link rel="icon" href="/favicon.ico" sizes="32x32 48x48"><link rel="icon" type="image/png" href="/assets/img/favicon.png"><link rel="apple-touch-icon" href="/assets/img/favicon.png">
{lcp_link}<link rel="preload" href="/assets/fonts/archivo-wdth.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css?v={V_CSS}">
<script type="application/ld+json">{json.dumps(ld)}</script>
</head>
<body>
<!-- Google Tag Manager (noscript) --><noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-599JSR5J" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript><!-- End Google Tag Manager (noscript) -->
<a class="skip" href="#main">Skip to content</a>'''

def header(active):
    links = [('/', 'Home'), ('/about/', 'About'), ('/services/', 'Services'), ('/projects/', 'Projects'), ('/contact/', 'Contact')]
    nav = ''.join(f'<a href="{h}"{" aria-current=page" if h == active else ""}>{t}</a>' for h, t in links)
    dl = ''.join(f'<a href="{h}"{" aria-current=page" if h == active else ""}>{t}</a>' for h, t in links)
    return f'''<header class="hdr"><div class="wrap">
<a class="brand" href="/" aria-label="JD Excavation home"><img src="/assets/img/logo-emblema-128.webp" srcset="/assets/img/logo-emblema-128.webp 1x, /assets/img/logo-emblema-256.webp 2x, /assets/img/logo-emblema-384.webp 3x" alt="JD Excavations logo" width="128" height="93" decoding="async"><span>JD Excavation<small>DALLAS · TEXAS</small></span></a>
<nav class="nav" aria-label="Main">{nav}</nav>
<div class="hdr-actions">
<a class="btn btn-hv hdr-cta" href="tel:{PHONE_T}">{I['phone']} {PHONE_D}</a>
<button class="theme-btn" type="button" aria-label="Light mode" title="Light mode" aria-pressed="false" hidden>{I['sun']}</button>
<button class="menu-btn" aria-label="Open menu" aria-expanded="false">{I['menu']}</button>
</div>
</div><nav class="drawer" aria-label="Mobile">{dl}<a href="tel:{PHONE_T}" class="hl">Call {PHONE_D}</a></nav></header>
<main id="main">'''

def footer():
    return f'''</main>
<footer><div class="wrap">
<div class="f-grid">
<div class="f-logo"><img src="/assets/img/logo-emblema-256.webp" srcset="/assets/img/logo-emblema-256.webp 1x, /assets/img/logo-emblema-384.webp 2x" alt="JD Excavations logo" width="256" height="186" loading="lazy" decoding="async"><p>Excavation, tunneling and underground utility services for commercial and infrastructure projects in Dallas and surrounding counties.</p></div>
<div><h4>NAVIGATE</h4><ul><li><a href="/">Home</a></li><li><a href="/about/">About Us</a></li><li><a href="/services/">Services</a></li><li><a href="/#equipment">Equipment</a></li><li><a href="/projects/">Projects</a></li><li><a href="/contact/">Contact</a></li><li><a href="/privacy-policy/">Privacy Policy</a></li></ul></div>
<div><h4>SERVICES</h4><ul><li><a href="/services/directional-boring/">Directional Boring</a></li><li><a href="/services/utility-trenching/">Utility Trenching</a></li><li><a href="/services/excavation/">Excavation</a></li><li><a href="/services/pipe-rehabilitation-repairs/">Pipe Rehabilitation</a></li><li><a href="/services/tunneling/">Tunneling</a></li></ul></div>
<div><h4>CONTACT</h4><ul><li><a href="tel:{PHONE_T}">{PHONE_D}</a></li><li><a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="https://www.jdtunneling.com" target="_blank" rel="noopener">www.jdtunneling.com</a></li><li>Dallas, Texas</li></ul></div>
</div>
<div class="f-bottom"><span>© <span data-year>2026</span> JD Excavation · Dallas, Texas</span><span class="mono">Safety · Efficiency · Commitment</span></div>
</div></footer>
<a class="fe-badge" href="https://wa.me/{WA}?text=Hi%20JD%20Excavation%2C%20I%27d%20like%20a%20free%20estimate." target="_blank" rel="noopener" aria-label="Free estimates — request on WhatsApp"><img src="/assets/img/fe-badge.webp" alt="JD Excavations Free Estimates" width="240" height="240" loading="lazy" decoding="async"></a>
<div class="lb" role="dialog" aria-modal="true" aria-label="Photo viewer"><button aria-label="Close">×</button><img alt=""><p></p></div>
<script src="/assets/site.js?v={V_JS}" defer></script>
<!-- Chatbot WebLab --><script src="https://weblab-chatbot-backend-dxxn.onrender.com/api/chatbot-integration/de7cf6a0-39f8-4ef9-a8e5-b0cbdbe0be27/install" async></script>
</body></html>'''

def band():
    return f'''<section class="band"><div class="wrap">
<div><span class="mono">Free estimates</span><h2>Ready to start<br>your project?</h2></div>
<div><p>Tell us what you need and get a free quote. One call puts a JD crew on your site.</p><div class="btns" style="margin-top:18px"><a class="btn btn-dark" href="tel:{PHONE_T}">{I['phone']} Call {PHONE_D}</a><a class="btn btn-dark" href="https://wa.me/{WA}" target="_blank" rel="noopener">{I['wa']} WhatsApp</a></div></div>
</div></section>'''

def contact(preselect_service=None, kicker='06 / Contact'):
    opts = ''.join(
        f'<option{" selected" if preselect_service == s[0] else ""}>{html.escape(s[0])}</option>'
        for s in SERVICES_ALL
    )
    copts = ''.join(f'<option>{c} County</option>' for c in COUNTIES)
    return f'''<section id="contact"><div class="wrap contact">
<div><span class="mono kicker">{kicker}</span><h2 style="margin-top:14px">Let’s build<br><span class="hl">something solid.</span></h2>
<p class="lead" style="margin-top:18px">Send the details of your job and we’ll get back to you with a free quote.</p>
<div class="info-list">
<a href="tel:{PHONE_T}"><span class="ico">{I['phone']}</span><span><small>Call us</small><b>{PHONE_D}</b></span></a>
<a href="https://wa.me/{WA}" target="_blank" rel="noopener"><span class="ico">{I['wa']}</span><span><small>WhatsApp</small><b>Message the crew</b></span></a>
<a href="mailto:{EMAIL}"><span class="ico">{I['mail']}</span><span><small>Email</small><b>{EMAIL}</b></span></a>
<a href="https://www.jdtunneling.com" target="_blank" rel="noopener"><span class="ico">{I['globe']}</span><span><small>Website</small><b>www.jdtunneling.com</b></span></a>
<div><span class="ico">{I['pin']}</span><span><small>Based in</small><b>Dallas, Texas</b></span></div>
</div></div>
<div class="card reveal"><form id="quote" novalidate>
<h3>Request a free quote</h3>
<div class="two"><label>Name<input name="name" autocomplete="name" required></label><label>Phone<input name="phone" type="tel" autocomplete="tel" required></label></div>
<div class="two"><label>Service<select name="service"><option value="">Select a service</option>{opts}</select></label><label>County<select name="county"><option value="">Select a county</option>{copts}<option>Other</option></select></label></div>
<label>Project details<textarea name="message" rows="4" placeholder="Address, type of work, timeline…"></textarea></label>
<div class="form-actions"><button class="btn btn-hv" type="submit">{I['wa']} Send via WhatsApp</button><button class="btn btn-ghost" type="button" id="send-email">{I['mail']} Send by email</button></div>
<p class="note">Your message opens in WhatsApp or your email app — nothing is stored on this site.</p>
</form></div>
</div></section>'''

def area_section(kicker='05 / Service area'):
    pins = [('Dallas', 50, 50, 'hq'), ('Collin', 52, 18, ''), ('Denton', 24, 20, ''), ('Tarrant', 18, 50, ''), ('Rockwall', 80, 40, ''), ('Kaufman', 80, 66, ''), ('Ellis', 50, 84, ''), ('Johnson', 22, 80, '')]
    pinh = ''.join(f'<span class="pin {c}" style="left:{x}%;top:{y}%">{n.upper()}</span>' for n, x, y, c in pins)
    return f'''<section id="area" style="background:var(--graphite)"><div class="wrap area">
<div class="radar reveal" role="img" aria-label="Service area map centered on Dallas with surrounding counties"><span class="sweep"></span>{pinh}</div>
<div><span class="mono kicker">{kicker}</span><h2 style="margin-top:14px">Serving Dallas<br>&amp; surrounding counties</h2>
<ul class="counties" data-fill>{''.join(f'<li>{c} County</li>' for c in COUNTIES)}</ul>
<p class="mono" style="margin-top:26px;color:var(--mute)">Your project type</p>
<div class="types">{''.join(f'<span>{t}</span>' for t in TYPES)}</div>
</div></div></section>'''

def home():
    svc = ''.join(
        f'<a class="svc reveal" href="{href}">{img(i, a, sizes="(min-width:1100px) 25vw, (min-width:700px) 50vw, 100vw")}<span class="arrow">↗</span><div class="in"><span class="no">0{n+1}</span><h3>{t}</h3><p>{d}</p></div></a>'
        for n, (t, d, i, a, href) in enumerate(CORE)
    )
    gal_pick = [GALLERY[0], GALLERY[1], GALLERY[2], GALLERY[9], GALLERY[6]]
    gal = ''.join(
        f'<a href="/assets/img/{g[1]}-1600.webp" data-lb data-t="{g[0]}" class="{"wide" if k == 0 else ""}">{img(g[1], g[2], sizes="(min-width:900px) 25vw, 50vw")}<span>{g[0]}</span></a>'
        for k, g in enumerate(gal_pick)
    )
    return head(
        'JD Excavation | Excavation & Tunneling in Dallas, TX',
        'JD Excavation provides excavation, tunneling, directional boring, and utility services in Dallas, TX and surrounding counties. Free quotes: 469 251 6415.',
        '/',
        lcp='hero-crew',
    ) + header('/') + f'''
<section class="hero" style="padding:0">
<picture>{img('hero-crew', 'JD Excavation supervisor reviewing a trench while crew members dig by hand', sizes='100vw', eager=True, thumb=False)}</picture>
<div class="depth" aria-hidden="true"><span>0 FT</span><span>2 FT</span><span>4 FT</span><span>6 FT</span><span>8 FT</span></div>
<div class="wrap">
<span class="mono kicker">Dallas, Texas · Underground utilities</span>
<h1 style="margin-top:18px"><span class="row">Dallas, TX</span><span class="row">Excavation &amp;</span><span class="row hl">Tunneling.</span></h1>
<p class="lead">Safety, Efficiency, Commitment. Reliable excavation, tunneling and underground utility services for commercial and infrastructure projects in Dallas and surrounding areas.</p>
<div class="hero-actions"><a class="btn btn-hv" href="/contact/">Request a free quote {I['arrow']}</a><a class="btn btn-ghost" href="tel:{PHONE_T}">{I['phone']} Call {PHONE_D}</a></div>
<div class="coords mono"><span>32.7767° N · 96.7970° W</span><span><b data-count="8" style="font-weight:inherit">8</b> counties served</span><span>Free estimates</span></div>
</div></section>
<div class="ticker" aria-hidden="true"><div class="track"><div class="tk">{TICKER}</div><div class="tk" aria-hidden="true">{TICKER}</div></div></div>

<section class="light" id="about"><div class="wrap about">
<div class="about-img reveal">{img('crew-trench', 'Two JD Excavation crew members working beside a residential trench')}<span class="tag mono">Field crew · Dallas, TX</span></div>
<div><span class="mono kicker">01 / About us</span><h2 style="margin-top:14px">Who we are</h2>
<p class="lead" style="margin-top:18px">JD Excavation provides construction and underground infrastructure services, focusing on safety, efficiency and customer commitment.</p>
<p style="margin-top:14px;color:#4b4d52">From a single access hole under a slab to directional boring across a commercial site, our crews show up equipped, plan the dig, and leave the job clean.</p>
<div class="facts"><div><b>Safety</b><span>focused</span></div><div><b>Project</b><span>commitment</span></div><div><b>Dallas, TX</b><span>service area</span></div></div>
<div style="margin-top:24px"><a class="btn btn-dark" href="/about/">More about our crew {I['arrow']}</a></div>
</div></div></section>
<div class="strata" aria-hidden="true"></div>

<section id="services"><div class="wrap">
<div class="sec-head"><div><span class="mono kicker">02 / Sitework &amp; underground utilities</span><h2 style="margin-top:14px">Our services</h2></div><a class="btn btn-ghost" href="/services/">View all <b data-count="15" style="font-weight:inherit">15</b> services {I['arrow']}</a></div>
<div class="svc-grid" data-fill>{svc}</div>
</div></section>

<section style="padding-top:0"><div class="wrap feature">
<div class="vid reveal"><video autoplay muted loop playsinline preload="metadata" poster="/assets/img/slab-video-poster.webp" aria-label="Video of a slab access excavation exposing a buried pipe"><source src="/assets/video/slab-access.mp4" type="video/mp4"></video><span class="rec mono">On site</span></div>
<div><span class="mono kicker">Specialty</span><h2 style="margin-top:14px">Under-slab<br>access &amp; tunneling</h2>
<p class="lead" style="margin-top:18px">Excavate tunnels beneath existing structures to reach buried plumbing and other utilities — without tearing up the floor above.</p>
<ul class="checks"><li><a href="/services/tunneling/">Tunneling beneath homes &amp; commercial slabs</a></li><li><a href="/services/slab-access/">Slab access</a> &amp; <a href="/services/access-holes/">targeted access holes</a></li><li><a href="/services/water-line-exposure/">Water</a>, <a href="/services/sewer-line-excavation/">sewer</a> &amp; <a href="/services/gas-line-exposure/">gas line exposure</a></li></ul>
</div></div></section>

<section class="light" id="equipment"><div class="wrap">
<div class="sec-head"><div><span class="mono kicker">03 / Excavation &amp; drilling</span><h2 style="margin-top:14px">Equipment</h2></div></div>
<div class="equip">
<article class="eq reveal">{img('jcb-trench', 'JCB excavator and worker beside a stone retaining wall')}<div class="in"><h3>JCB Excavators</h3><p>Powerful and versatile excavators for digging, trenching and site work.</p><div class="spec"><span>DIGGING</span><span>TRENCHING</span><span>SITE WORK</span></div></div></article>
<article class="eq reveal">{img('vermeer', 'Side view of the Vermeer D20x22 directional boring machine')}<div class="in"><h3>Vermeer D20X22</h3><p>Directional drilling equipment for efficient, low-impact utility installation.</p><div class="spec"><span>HDD</span><span>LOW IMPACT</span><span>UTILITY INSTALL</span></div></div></article>
</div></div></section>

<section id="projects"><div class="wrap">
<div class="sec-head"><div><span class="mono kicker">04 / In the field</span><h2 style="margin-top:14px">Projects</h2></div><a class="btn btn-ghost" href="/projects/">View all projects {I['arrow']}</a></div>
<div class="gal">{gal}</div>
</div></section>
''' + area_section() + band() + contact() + footer()

def about_page():
    return head(
        'About JD Excavation | Excavation & Tunneling in Dallas, TX',
        'Learn about JD Excavation in Dallas, TX. Field crews providing excavation, tunneling, directional boring, and utility work across 8 DFW counties.',
        '/about/',
        lcp='crew-trench',
        page_type='AboutPage',
        crumbs=[('Home', '/'), ('About Us', '/about/')],
    ) + header('/about/') + f'''
<section class="phero">{phero_img('crew-trench')}<div class="wrap">
<p class="crumbs mono"><a href="/">Home</a> / About Us</p>
<span class="mono kicker">Dallas, Texas</span>
<h1 style="margin-top:16px">About <span class="hl">JD Excavation</span> in Dallas, TX</h1>
<p class="lead">Construction, excavation, tunneling, and underground utility services built on safety, efficiency, and customer commitment.</p>
<div class="hero-actions" style="margin-top:26px"><a class="btn btn-hv" href="/contact/">Request a free quote {I['arrow']}</a><a class="btn btn-ghost" href="/services/">Explore 15 services</a></div>
</div></section>

<section class="light"><div class="wrap about">
<div class="about-img reveal">{img('hero-crew', 'JD Excavation supervisor reviewing a trench while crew members dig by hand')}<span class="tag mono">Field crew · Dallas, TX</span></div>
<div><span class="mono kicker">Who we are</span><h2 style="margin-top:14px">Equipped crews.<br>Clean execution.</h2>
<p class="lead" style="margin-top:18px">JD Excavation provides construction and underground infrastructure services across Dallas, Texas and surrounding counties.</p>
<p style="margin-top:14px;color:#4b4d52">From a single targeted access hole under a concrete slab to directional boring across a commercial site, our crews show up equipped, plan the dig carefully, and leave every job site clean.</p>
<div class="facts"><div><b>Safety</b><span>focused</span></div><div><b>Efficiency</b><span>on site</span></div><div><b>8 Counties</b><span>DFW area</span></div></div>
</div></div></section>
<div class="strata" aria-hidden="true"></div>

<section><div class="wrap">
<div class="sec-head"><div><span class="mono kicker">How we work</span><h2 style="margin-top:14px">Safety, efficiency &amp; commitment</h2></div></div>
<div class="steps" data-fill>
<div class="step reveal"><b>Safety first</b><p>We mark work zones, dig carefully around existing water, sewer, and gas lines, and keep sites protected from start to finish.</p></div>
<div class="step reveal"><b>Right equipment</b><p>Our crews pair JCB excavators, our Vermeer D20X22 directional drill, and skilled hand excavation to fit each site.</p></div>
<div class="step reveal"><b>Clear estimates</b><p>Every project starts with a straightforward, no-cost quote by phone, WhatsApp, or email — with direct communication to the crew.</p></div>
</div>
</div></section>

<section class="light"><div class="wrap">
<div class="sec-head"><div><span class="mono kicker">Equipment</span><h2 style="margin-top:14px">In our fleet</h2></div><a class="btn btn-dark" href="/projects/">See our work {I['arrow']}</a></div>
<div class="equip">
<article class="eq reveal">{img('jcb-trench', 'JCB excavator and worker beside a stone retaining wall')}<div class="in"><h3>JCB Excavators</h3><p>Powerful and versatile excavators for digging, trenching and site work.</p><div class="spec"><span>DIGGING</span><span>TRENCHING</span><span>SITE WORK</span></div></div></article>
<article class="eq reveal">{img('vermeer', 'Side view of the Vermeer D20x22 directional boring machine')}<div class="in"><h3>Vermeer D20X22</h3><p>Directional drilling equipment for efficient, low-impact utility installation.</p><div class="spec"><span>HDD</span><span>LOW IMPACT</span><span>UTILITY INSTALL</span></div></div></article>
</div></div></section>
''' + area_section('Service area') + band() + contact(kicker='Contact') + footer()

def contact_page():
    return head(
        'Contact JD Excavation | Free Excavation Quotes in Dallas, TX',
        'Request a free excavation, tunneling, or utility work quote in Dallas, TX. Call 469 251 6415, message us on WhatsApp, or send project details online.',
        '/contact/',
        lcp='jcb-trench',
        page_type='ContactPage',
        crumbs=[('Home', '/'), ('Contact', '/contact/')],
    ) + header('/contact/') + f'''
<section class="phero">{phero_img('jcb-trench')}<div class="wrap">
<p class="crumbs mono"><a href="/">Home</a> / Contact</p>
<span class="mono kicker">Free estimates · Dallas, TX</span>
<h1 style="margin-top:16px">Contact <span class="hl">JD Excavation</span> in Dallas, TX</h1>
<p class="lead">Call, message us on WhatsApp, or send your project details below for a free excavation, tunneling, or directional boring quote.</p>
<div class="hero-actions" style="margin-top:26px"><a class="btn btn-hv" href="tel:{PHONE_T}">{I['phone']} Call {PHONE_D}</a><a class="btn btn-ghost" href="https://wa.me/{WA}" target="_blank" rel="noopener">{I['wa']} WhatsApp</a></div>
</div></section>
''' + contact(kicker='Get in touch') + area_section('Where we work') + footer()

def services():
    def rows(lst, start, dark=False):
        cls = 'srow srow-link reveal dark' if dark else 'srow srow-link reveal'
        return ''.join(
            f'<a class="{cls}" id="{slug(t)}" href="/services/{slug(t)}/">'
            f'{img(i, t + " in Dallas, TX — JD Excavation", sizes="140px", thumb=True)}'
            f'<div><span class="no">{start+n:02d}</span><h3>{html.escape(t)}</h3><p>{html.escape(d)}</p><span class="more">View service details ↗</span></div></a>'
            for n, (t, d, i) in enumerate(lst)
        )
    return head(
        'Excavation & Utility Services in Dallas, TX | JD Excavation',
        "Explore JD Excavation's 15 excavation, directional boring, trenching, tunneling, and underground utility services in Dallas, TX and surrounding counties.",
        '/services/',
        lcp='jcb-sunset',
        crumbs=[('Home', '/'), ('Services', '/services/')],
    ) + header('/services/') + f'''
<section class="phero">{phero_img('jcb-sunset')}<div class="wrap">
<p class="crumbs mono"><a href="/">Home</a> / Services</p>
<span class="mono kicker">Dallas, Texas</span><h1 style="margin-top:16px">Excavation &amp;<br><span class="hl">underground</span> services</h1>
<p class="lead">Construction and underground utility work for commercial, municipal, and infrastructure projects in the Dallas area.</p>
<div class="hero-actions" style="margin-top:26px"><a class="btn btn-hv" href="/contact/">Request a free quote {I['arrow']}</a><a class="btn btn-ghost" href="tel:{PHONE_T}">{I['phone']} {PHONE_D}</a></div>
</div></section>
<section class="light"><div class="wrap">
<div class="sec-head"><div><span class="mono kicker">A / Excavation and utility work</span><h2 style="margin-top:14px">Utility work</h2></div><span class="mono" style="color:#55575c">11 services</span></div>
<div class="slist" data-fill>{rows(UTIL, 1)}</div>
</div></section>
<div class="strata" aria-hidden="true"></div>
<section><div class="wrap">
<div class="sec-head"><div><span class="mono kicker">B / Site and infrastructure services</span><h2 style="margin-top:14px">Site &amp; infrastructure</h2></div><span class="mono" style="color:var(--mute)">4 services</span></div>
<div class="slist" data-fill>{rows(SITE_SVC, 12, dark=True)}</div>
</div></section>
<section style="padding-top:0"><div class="wrap">
<div class="sec-head"><div><span class="mono kicker">How it works</span><h2 style="margin-top:14px">From call to dig</h2></div></div>
<div class="steps" data-fill><div class="step reveal"><b>Tell us the job</b><p>Call, WhatsApp or send the quote form with the address and type of work.</p></div><div class="step reveal"><b>Free quote</b><p>We review the scope and give you a clear, no-cost estimate.</p></div><div class="step reveal"><b>Safe, on-time work</b><p>Our crew arrives equipped and completes the work safely and on schedule.</p></div></div>
</div></section>
''' + band() + contact() + footer()

def service_detail_page(svc_slug):
    name, short_desc, img_key = SVC_BY_SLUG[svc_slug]
    d = SERVICE_DETAILS[svc_slug]
    path = f'/services/{svc_slug}/'
    service_ld = {
        "@type": "Service",
        "@id": SITE + path + '#service',
        "name": f"{name} in Dallas, TX",
        "serviceType": name,
        "description": d['desc'],
        "url": SITE + path,
        "provider": {"@id": SITE + '/#business'},
        "areaServed": [{"@type": "AdministrativeArea", "name": f"{c} County, TX"} for c in COUNTIES],
    }
    bullets_html = ''.join(f'<li>{html.escape(b)}</li>' for b in d['bullets'])
    rel_cards = ''.join(
        f'<a class="rel-card reveal" href="/services/{rs}/">'
        f'<div><h3>{html.escape(SVC_BY_SLUG[rs][0])}</h3><p style="margin-top:8px">{html.escape(SVC_BY_SLUG[rs][1])}</p></div>'
        f'<span class="more">View service ↗</span></a>'
        for rs in d['related']
    )
    return head(
        d['title'],
        d['desc'],
        path,
        lcp=img_key,
        crumbs=[('Home', '/'), ('Services', '/services/'), (name, path)],
        extra_graph=[service_ld],
    ) + header('/services/') + f'''
<section class="phero">{phero_img(img_key)}<div class="wrap">
<p class="crumbs mono"><a href="/">Home</a> / <a href="/services/">Services</a> / {html.escape(name)}</p>
<span class="mono kicker">Dallas &amp; DFW · Underground Services</span>
<h1 style="margin-top:16px">{d['h1']}</h1>
<p class="lead">{html.escape(d['lead'])}</p>
<div class="hero-actions" style="margin-top:26px"><a class="btn btn-hv" href="#contact">Request a free quote {I['arrow']}</a><a class="btn btn-ghost" href="tel:{PHONE_T}">{I['phone']} Call {PHONE_D}</a></div>
</div></section>

<section class="light"><div class="wrap svc-detail">
<div class="svc-detail-img reveal">{img(img_key, d['alt'], sizes='(min-width:900px) 48vw, 100vw')}<span class="tag mono">{html.escape(name)} · Dallas, TX</span></div>
<div>
<span class="mono kicker">Service overview</span>
<h2 style="margin-top:14px">What to expect</h2>
<p class="lead" style="margin-top:18px">{html.escape(d['p1'])}</p>
<p style="margin-top:14px;color:#4b4d52">{html.escape(d['p2'])}</p>
<ul class="checks" style="margin-top:22px">{bullets_html}</ul>
<div class="hero-actions" style="margin-top:26px"><a class="btn btn-dark" href="/projects/">View field projects {I['arrow']}</a><a class="btn btn-hv" href="/services/">All 15 services</a></div>
</div>
</div></section>
<div class="strata" aria-hidden="true"></div>

<section><div class="wrap">
<div class="sec-head"><div><span class="mono kicker">How it works</span><h2 style="margin-top:14px">From call to dig</h2></div></div>
<div class="steps" data-fill>
<div class="step reveal"><b>Tell us the job</b><p>Call {PHONE_D}, message us on WhatsApp, or send the quote form with your Dallas-area address and scope.</p></div>
<div class="step reveal"><b>Free quote</b><p>We review access, depth, and utility needs and give you a clear, no-cost estimate.</p></div>
<div class="step reveal"><b>Safe, on-time work</b><p>Our crew arrives equipped and completes your {html.escape(name.lower())} work safely and cleanly.</p></div>
</div>
</div></section>

<section style="padding-top:0"><div class="wrap">
<div class="sec-head"><div><span class="mono kicker">Related services</span><h2 style="margin-top:14px">Explore more services</h2></div><a class="btn btn-ghost" href="/services/">View all 15 {I['arrow']}</a></div>
<div class="rel-grid">{rel_cards}</div>
</div></section>
''' + area_section('Service area') + band() + contact(preselect_service=name, kicker='Free quote') + footer()

def recent_item(k, f, t, a, c, w, h):
    u = html.escape(DBX + f)
    if k == 'v':
        return (
            f'<a href="{u}" data-lb data-v data-t="{html.escape(t)}" data-c="recent {c}" class="vcard" aria-label="Play video: {html.escape(a)}">'
            f'<video muted playsinline preload="none" disablepictureinpicture tabindex="-1" aria-hidden="true" width="{w}" height="{h}"></video>'
            f'<i class="play" aria-hidden="true"></i><span>{html.escape(t)} · Video</span></a>'
        )
    return (
        f'<a href="{u}" data-lb data-t="{html.escape(t)}" data-c="recent {c}">'
        f'<img data-src="{u}" alt="{html.escape(a)}" loading="lazy" decoding="async" width="{w}" height="{h}">'
        f'<span>{html.escape(t)}</span></a>'
    )

def projects():
    cats = [('all', 'All'), ('recent', 'Recent work'), ('trenching', 'Trenching'), ('utilities', 'Utilities'), ('tunneling', 'Tunneling & access'), ('equipment', 'Equipment')]
    fb = ''.join(f'<button type="button" data-f="{k}" aria-pressed="{str(k == "all").lower()}">{v}</button>' for k, v in cats)
    items = ''.join(
        f'<a href="/assets/img/{i}-1600.webp" data-lb data-t="{t}" data-c="{c}">'
        f'{img(i, a, sizes="(min-width:1100px) 25vw, (min-width:700px) 33vw, 50vw", thumb=True)}'
        f'<span>{t}</span></a>'
        for t, i, a, c in GALLERY
    )
    items = ''.join(recent_item(*r) for r in RECENT) + items
    total = len(RECENT) + len(GALLERY)
    return head(
        'Excavation & Utility Projects in Dallas, TX | JD Excavation',
        'Explore photos and videos of residential trenching, underground utilities, tunneling, and directional boring projects by JD Excavation in Dallas, TX.',
        '/projects/',
        lcp='vermeer',
        crumbs=[('Home', '/'), ('Projects', '/projects/')],
    ) + header('/projects/') + f'''
<section class="phero">{phero_img('vermeer')}<div class="wrap">
<p class="crumbs mono"><a href="/">Home</a> / Projects</p>
<span class="mono kicker">Dallas, Texas</span><h1 style="margin-top:16px">Our <span class="hl">projects</span></h1>
<p class="lead">Explore photos and videos of residential trenching, underground utilities, tunneling, and directional boring.</p>
</div></section>
<section><div class="wrap">
<div class="sec-head"><div><span class="mono kicker">Project gallery</span><h2 style="margin-top:14px">In the field</h2></div><span class="mono" style="color:var(--mute)"><b data-count="{total}" style="font-weight:inherit">{total}</b> photos &amp; videos · tap to enlarge</span></div>
<div class="filters" role="toolbar" aria-label="Filter projects">{fb}</div>
<div class="masonry" data-fill>{items}</div>
</div></section>
''' + band() + contact() + footer()

def not_found():
    return head(
        'Page not found | JD Excavation',
        'The page you are looking for could not be found. Return to JD Excavation for excavation and underground utility services in Dallas, Texas.',
        '/404.html',
        robots='noindex,nofollow',
        lcp='jcb-sunset',
    ) + header('') + f'''
<section class="phero">{phero_img('jcb-sunset')}<div class="wrap">
<p class="crumbs mono"><a href="/">Home</a> / Page not found</p>
<span class="mono kicker">404</span>
<h1 style="margin-top:16px">Page <span class="hl">not found</span></h1>
<p class="lead">The page you are looking for could not be found. It may have been moved, or the link may be incorrect.</p>
<div class="hero-actions" style="margin-top:26px">
<a class="btn btn-hv" href="/">Home {I['arrow']}</a>
<a class="btn btn-ghost" href="/about/">About</a>
<a class="btn btn-ghost" href="/services/">Services</a>
<a class="btn btn-ghost" href="/projects/">Projects</a>
<a class="btn btn-ghost" href="/contact/">Contact</a>
</div>
</div></section>
''' + band() + contact() + footer()

def privacy_page():
    mail = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
    tel = f'<a href="tel:{PHONE_T}">{PHONE_D}</a>'
    body = f'''
<section class="phero">{phero_img('crew-trench')}<div class="wrap">
<p class="crumbs mono"><a href="/">Home</a> / Privacy Policy</p>
<span class="mono kicker">JD Excavation · Dallas, Texas</span>
<h1 style="margin-top:16px">Privacy <span class="hl">Policy</span></h1>
<p class="lead">How JD Excavation handles information when you visit jdexcavations.com or contact us for a free quote.</p>
</div></section>

<section class="light"><div class="wrap"><article class="legal">
<p class="legal-meta mono">Effective date: December 22, 2026 · Last updated: December 22, 2026</p>
<p>This Privacy Policy explains what information JD Excavation (“JD Excavation,” “we,” “us”) collects through <a href="https://jdexcavations.com/">jdexcavations.com</a>, how it is used, and the choices you have. JD Excavation provides excavation, tunneling, directional boring, and underground utility services in Dallas, Texas and the surrounding Dallas–Fort Worth counties (Dallas, Rockwall, Tarrant, Kaufman, Collin, Ellis, Denton, and Johnson).</p>

<h2>1. Information you provide directly</h2>
<p>You can contact us by phone, WhatsApp, email, the quote form, or the chat window on this site. Depending on how you reach us, we may receive:</p>
<ul>
<li><b>Quote form.</b> The “Request a free quote” form asks for your name and phone number (required), the service you need, your county, and project details (for example, the address, type of work, and timeline). The form does not send this information to our website. When you press <b>Send via WhatsApp</b>, the details are placed into a WhatsApp message that opens in WhatsApp for you to review and send. When you press <b>Send by email</b>, the details are placed into an email to {EMAIL} that opens in your email app for you to review and send. We only receive the information if you actually send that WhatsApp message or email. As the form notes, nothing entered in it is stored on this site.</li>
<li><b>Phone calls</b> to {PHONE_D}, including your phone number and anything you tell us.</li>
<li><b>WhatsApp messages</b>, including your WhatsApp number, profile name, and the content you send.</li>
<li><b>Emails</b> to {EMAIL}, including your email address and the content of your message.</li>
<li><b>Chat messages</b> typed into the chat window on this site, including any contact details you choose to share there.</li>
</ul>
<p>Please avoid sending sensitive information (such as financial account numbers) through the form, WhatsApp, email, or chat.</p>

<h2>2. Information collected automatically</h2>
<p>When you visit the site, some information is collected automatically by analytics and measurement tools that are loaded through Google Tag Manager:</p>
<ul>
<li><b>Google Tag Manager</b> (container GTM-599JSR5J) loads the measurement tools below on every page of the site.</li>
<li><b>Google Analytics 4</b> (G-YGL764GDDF) collects information such as the pages you visit, the page that referred you, your approximate location, and device and browser information, and uses cookies to recognize browsers and sessions. It also records contact-related interactions as events, including clicks on our phone number (<code>click_phone</code>), clicks on “Send by email” (<code>click_send_email</code>), quote form submissions through WhatsApp (<code>submit_quote_whatsapp</code>), and clicks on the “Free estimates” WhatsApp badge (<code>click_free_estimate</code>). Google Analytics on this site is also configured with enhanced measurement (such as scrolls, outbound link clicks, and form interactions) and with automatic collection of user-provided data, which can detect contact details such as an email address, phone number, or address entered into forms on the site.</li>
<li><b>Microsoft Clarity</b> (project zngrl714uf) records how visitors interact with the pages, such as clicks, scrolling, and mouse movement, to produce usage statistics and session insights, and uses cookies for this purpose.</li>
<li><b>Chat window (WebLab chatbot).</b> Every page loads a chat widget provided by WebLab and hosted on Render (weblab-chatbot-backend-dxxn.onrender.com). As part of loading it, the widget service receives technical request information and the address of the page you are on and the referring page. Messages you send in the chat are processed by that service so we can respond.</li>
<li><b>Hosting and server logs.</b> Like most websites, our hosting provider (Hostinger) may keep standard server logs, such as IP address, browser type, requested pages, and date and time, for security and operation.</li>
<li><b>Browser storage.</b> The site saves your light or dark mode preference in your browser’s local storage (key <code>jd-theme</code>). This stays on your device and is not sent to us. Fonts, images, and scripts of the site itself are served from jdexcavations.com.</li>
</ul>

<h2>3. Third-party services and external media</h2>
<p>Some parts of the site rely on services operated by other companies. When your browser loads content from them, or when you use them to contact us, they receive technical information such as your IP address and browser details, and they handle data under their own privacy policies:</p>
<ul>
<li><b>WhatsApp (Meta)</b> — used for WhatsApp links, the “Free estimates” badge, and quote form submissions sent via WhatsApp.</li>
<li><b>Google Tag Manager and Google Analytics</b> (Google) — tag management and website analytics.</li>
<li><b>Microsoft Clarity</b> (Microsoft) — usage analytics and session insights.</li>
<li><b>WebLab chatbot on Render</b> — the chat window shown on the site.</li>
<li><b>Dropbox</b> — recent project photos and videos on our <a href="/projects/">Projects</a> page are loaded from a shared Dropbox folder, so your browser contacts Dropbox to display them.</li>
<li><b>External links</b> — the site links to our related website <a href="https://www.jdtunneling.com" target="_blank" rel="noopener">www.jdtunneling.com</a> and to WhatsApp. We are not responsible for the privacy practices of websites or apps we link to.</li>
</ul>

<h2>4. How we use information</h2>
<ul>
<li>To respond to your quote requests and questions, prepare estimates, and schedule and carry out work.</li>
<li>To communicate with you about your project by phone, WhatsApp, or email.</li>
<li>To understand how visitors use the site and which contact options they use, so we can improve the site and our service.</li>
<li>To keep the site secure and working properly, and to comply with legal obligations.</li>
</ul>

<h2>5. Data sharing</h2>
<p>We do not sell your personal information. We share information only with the service providers and tools needed to operate the website or to respond to your requests (such as those listed above), when you ask us to, or when required by law or to protect our rights, our customers, or the safety of others.</p>

<h2>6. Data retention and security</h2>
<p>We keep inquiry information (such as calls, messages, and emails) for as long as needed to respond to you, manage your project, keep normal business records, or meet legal requirements, and then delete it or stop using it. Analytics data is retained according to the settings and policies of Google Analytics and Microsoft Clarity. We use reasonable measures to protect the information we receive, but no method of transmission or storage is completely secure.</p>

<h2>7. Your choices and privacy rights</h2>
<ul>
<li><b>Cookies.</b> You can block or delete cookies in your browser settings. The site will still work, although some analytics features may not.</li>
<li><b>Google Analytics.</b> You can opt out of Google Analytics across websites with the <a href="https://tools.google.com/dlpage/gaoptout" target="_blank" rel="noopener">Google Analytics Opt-out Browser Add-on</a>.</li>
<li><b>Contact preferences.</b> The quote form only shares your details if you choose to send the WhatsApp message or email, and you can always contact us by phone instead.</li>
<li><b>Access, correction, and deletion.</b> You can ask us what inquiry information we have about you, and ask us to correct or delete it, by emailing {mail} or calling {tel}. We will respond to reasonable requests. If you are a Texas resident, you can make the same requests through these contact details.</li>
</ul>

<h2>8. Children’s privacy</h2>
<p>This site is intended for adults looking for excavation and utility services. It is not directed to children under 13, and we do not knowingly collect personal information from children. If you believe a child has sent us personal information, please contact us and we will delete it.</p>

<h2>9. Updates to this policy</h2>
<p>We may update this Privacy Policy when the site, the tools it uses, or our practices change. When we do, we will post the updated version on this page and change the “Last updated” date above.</p>

<h2>10. Contact us</h2>
<p>If you have questions about this Privacy Policy or about your information, contact JD Excavation:</p>
<ul class="legal-contact">
<li>Phone: {tel}</li>
<li>Email: {mail}</li>
<li>WhatsApp: <a href="https://wa.me/{WA}" target="_blank" rel="noopener">Message the crew</a></li>
<li>Location: Dallas, Texas</li>
</ul>
</article></div></section>
'''
    return head(
        'Privacy Policy | JD Excavation, Dallas, TX',
        'Read how JD Excavation handles information from visitors and quote requests on jdexcavations.com, including WhatsApp, email, analytics, and your choices.',
        '/privacy-policy/',
        crumbs=[('Home', '/'), ('Privacy Policy', '/privacy-policy/')],
    ) + header('') + body + footer()

def write_favicon():
    src = os.path.join(OUT, 'assets', 'img', 'favicon.png')
    dst = os.path.join(OUT, 'favicon.ico')
    im = Image.open(src).convert('RGBA')
    im.save(dst, format='ICO', sizes=[(32, 32), (48, 48)])

pages = {
    'index.html': home(),
    'about/index.html': about_page(),
    'services/index.html': services(),
    'projects/index.html': projects(),
    'contact/index.html': contact_page(),
    '404.html': not_found(),
    'privacy-policy/index.html': privacy_page(),
}
sitemap_urls = ['/', '/about/', '/services/', '/projects/', '/contact/', '/privacy-policy/']

for t, _d, _i in SERVICES_ALL:
    s = slug(t)
    pages[f'services/{s}/index.html'] = service_detail_page(s)
    sitemap_urls.append(f'/services/{s}/')

for p, h in pages.items():
    path = os.path.join(OUT, p)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as fp:
        fp.write(h)

with open(os.path.join(OUT, 'robots.txt'), 'w', encoding='utf-8', newline='\n') as fp:
    fp.write(('User-agent: *\nAllow: /\nSitemap: ' + SITE + '/sitemap.xml\n') if INDEX else 'User-agent: *\nDisallow: /\n')

with open(os.path.join(OUT, 'sitemap.xml'), 'w', encoding='utf-8', newline='\n') as fp:
    urls_xml = ''.join(f'\n  <url><loc>{SITE}{u}</loc><lastmod>{LASTMOD}</lastmod></url>' for u in sitemap_urls)
    fp.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls_xml}\n</urlset>\n')

write_favicon()
print(f'built {len(pages)} pages + robots.txt + sitemap.xml ({len(sitemap_urls)} URLs) + favicon.ico')
