#!/usr/bin/env python3
"""Genera las páginas estáticas (incl. 404.html), robots.txt, sitemap.xml y favicon.ico en la raíz del repo. Uso: python3 build-src/build.py"""
import json, os, html, re, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = ROOT
# URL pública de la propuesta. Al lanzar en jdexcavations.com: cambiar SITE y poner INDEX = True
SITE = 'https://jdexcavations.com'
INDEX = True
PHONE_D, PHONE_T, WA = '469 251 6415', '+14692516415', '14692516415'
EMAIL = 'info@jdexcavations.com'
def ver(f): return hashlib.sha1(open(os.path.join(OUT,'assets',f),'rb').read()).hexdigest()[:10]
V_CSS, V_JS = ver('site.css'), ver('site.js')
COUNTIES = ['Dallas','Rockwall','Tarrant','Kaufman','Collin','Ellis','Denton','Johnson']
TYPES = ['Commercial','Municipal','Infrastructure','Underground Services','Site Preparation','Civil Construction']

def img(name, alt, cls='', sizes='(min-width: 900px) 50vw, 100vw', eager=False, w=1600, h=1000, thumb=False):
    small = f'/assets/img/{name}-400.webp 400w, ' if thumb else ''
    return (f'<img src="/assets/img/{name}-800.webp" srcset="{small}/assets/img/{name}-800.webp 800w, /assets/img/{name}-1600.webp 1600w" '
            f'sizes="{sizes}" alt="{html.escape(alt)}" width="{w}" height="{h}" {"fetchpriority=high" if eager else "loading=lazy"} decoding="async"{f" class={cls}" if cls else ""}>')

def phero_img(name):
    return (f'<img src="/assets/img/{name}-800.webp" srcset="/assets/img/{name}-800.webp 800w, /assets/img/{name}-1600.webp 1600w" '
            f'sizes="100vw" alt="" aria-hidden="true" width="1600" height="1000" fetchpriority="high" decoding="async">')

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

CRUMBS = {'/services/': 'Services', '/projects/': 'Projects'}
OG_ALT = 'JD Excavation crew and equipment at an excavation job site in Dallas, Texas'

def head(title, desc, path, og='og.jpg', robots=None, lcp=None):
    url = SITE + path
    noindex = (robots or '').startswith('noindex')
    robots_c = robots if robots is not None else ('index,follow' if INDEX else 'noindex,nofollow')
    lcp_link = (f'<link rel="preload" as="image" href="/assets/img/{lcp}-800.webp" imagesrcset="/assets/img/{lcp}-800.webp 800w, /assets/img/{lcp}-1600.webp 1600w" imagesizes="100vw" fetchpriority="high">\n') if lcp else ''
    ld = {"@type":"GeneralContractor","@id": SITE + '/#business',"name":"JD Excavation","description":"Excavation, tunneling and underground utility services in Dallas, Texas.",
          "url": SITE + '/', "telephone": PHONE_T, "image": SITE + '/assets/img/og.jpg', "logo": SITE + '/assets/img/logo.png',
          "address":{"@type":"PostalAddress","addressLocality":"Dallas","addressRegion":"TX","addressCountry":"US"},
          "geo":{"@type":"GeoCoordinates","latitude":32.7767,"longitude":-96.797},
          "areaServed":[{"@type":"AdministrativeArea","name":f"{c} County, TX"} for c in COUNTIES],
          "sameAs":["https://www.jdtunneling.com"],
          "hasOfferCatalog":{"@type":"OfferCatalog","name":"Excavation services","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s[0]}} for s in SERVICES_ALL]}}
    graph = [ld, {"@type":"WebSite","@id": SITE + '/#website',"url": SITE + '/',"name":"JD Excavation","inLanguage":"en-US","publisher":{"@id": SITE + '/#business'}}]
    if not noindex:
        graph.append({"@type":"WebPage","@id": url + '#webpage',"url": url,"name": title,"description": desc,"inLanguage":"en-US",
                      "isPartOf":{"@id": SITE + '/#website'},"about":{"@id": SITE + '/#business'},"primaryImageOfPage": SITE + '/assets/img/' + og})
    if path in CRUMBS:
        graph.append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item": SITE + '/'},
                      {"@type":"ListItem","position":2,"name": CRUMBS[path],"item": url}]})
    ld = {"@context":"https://schema.org","@graph": graph}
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
    links = [('/', 'Home'), ('/services/', 'Services'), ('/projects/', 'Projects'), ('/#area', 'Service Area'), ('/#contact', 'Contact')]
    nav = ''.join(f'<a href="{h}"{" aria-current=page" if h == active else ""}>{t}</a>' for h, t in links)
    dl = ''.join(f'<a href="{h}">{t}</a>' for h, t in links)
    return f'''<header class="hdr"><div class="wrap">
<a class="brand" href="/" aria-label="JD Excavation home"><img src="/assets/img/logo-emblema-128.webp" srcset="/assets/img/logo-emblema-128.webp 1x, /assets/img/logo-emblema-256.webp 2x, /assets/img/logo-emblema-384.webp 3x" alt="JD Excavations logo" width="128" height="93"><span>JD Excavation<small>DALLAS · TEXAS</small></span></a>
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
<div class="f-logo"><img src="/assets/img/logo-emblema-256.webp" srcset="/assets/img/logo-emblema-256.webp 1x, /assets/img/logo-emblema-384.webp 2x" alt="JD Excavations logo" width="256" height="186" loading="lazy"><p>Excavation, tunneling and underground utility services for commercial and infrastructure projects in Dallas and surrounding counties.</p></div>
<div><h4>NAVIGATE</h4><ul><li><a href="/">Home</a></li><li><a href="/#about">About Us</a></li><li><a href="/services/">Services</a></li><li><a href="/#equipment">Equipment</a></li><li><a href="/projects/">Projects</a></li><li><a href="/#contact">Contact</a></li></ul></div>
<div><h4>SERVICES</h4><ul><li><a href="/services/#directional-boring">Directional Boring</a></li><li><a href="/services/#utility-trenching">Trenching</a></li><li><a href="/services/#excavation">Excavation</a></li><li><a href="/services/#pipe-rehabilitation-repairs">Pipe Rehabilitation</a></li><li><a href="/services/#tunneling">Tunneling</a></li></ul></div>
<div><h4>CONTACT</h4><ul><li><a href="tel:{PHONE_T}">{PHONE_D}</a></li><li><a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp</a></li><li><a href="https://www.jdtunneling.com" target="_blank" rel="noopener">www.jdtunneling.com</a></li><li>Dallas, Texas</li></ul></div>
</div>
<div class="f-bottom"><span>© <span data-year>2026</span> JD Excavation · Dallas, Texas</span><span class="mono">Safety · Efficiency · Commitment</span></div>
</div></footer>
<a class="fe-badge" href="https://wa.me/{WA}?text=Hi%20JD%20Excavation%2C%20I%27d%20like%20a%20free%20estimate." target="_blank" rel="noopener" aria-label="Free estimates — request on WhatsApp"><img src="/assets/img/fe-badge.webp" alt="JD Excavations Free Estimates" width="240" height="240"></a>
<div class="lb" role="dialog" aria-modal="true" aria-label="Photo viewer"><button aria-label="Close">×</button><img alt=""><p></p></div>
<script src="/assets/site.js?v={V_JS}" defer></script>
<!-- Chatbot WebLab --><script src="https://weblab-chatbot-backend-dxxn.onrender.com/api/chatbot-integration/de7cf6a0-39f8-4ef9-a8e5-b0cbdbe0be27/install" async></script>
</body></html>'''

def slug(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')

CORE = [('Directional Boring', 'Create underground utility paths with minimal surface disruption.', 'vermeer', 'Vermeer D20x22 directional boring machine at a job site'),
        ('Trenching', 'Cut trenches for utility lines, drainage and underground installations.', 'trench-front-yard', 'Open utility trench marked with yellow caution tape in a front yard'),
        ('Excavation', 'Move earth and prepare sites for commercial and infrastructure work.', 'rock-excavation', 'Rocky excavation beside a residential walkway'),
        ('Pipe Rehabilitation', 'Repair or upgrade underground pipes to restore reliable flow.', 'pipes-under-slab', 'White utility pipes secured with metal hangers beneath a slab')]
UTIL = [('Directional Boring','Create underground paths for utilities with limited surface disruption.','vermeer'),
 ('Utility Trenching','Cut trenches for utility lines, drainage and other underground installations.','trench-front-yard'),
 ('Excavation','Remove earth and prepare work areas for commercial and infrastructure construction.','jcb-trench'),
 ('Pipe Rehabilitation & Repairs','Repair and rehabilitate existing underground piping.','pipes-under-slab'),
 ('Water Line Exposure','Excavate around existing water lines to provide access for inspection, repairs, or connections.','waterline'),
 ('Sewer Line Excavation','Expose buried sewer piping so damaged sections and connections can be reached for repair or replacement.','sewer-fitting'),
 ('Gas Line Exposure','Provide excavation access to existing gas lines for work by the utility provider or a qualified gas contractor.','tunnel-utilities'),
 ('Tunneling','Excavate tunnels beneath existing structures to reach buried plumbing and other utilities.','tunnel-pipe'),
 ('Slab Access','Create an access point to reach pipes beneath a concrete slab for inspection or repair.','slab-opening'),
 ('Access Holes','Excavate targeted openings to reach specific utility connections or sections of buried pipe.','access-brick'),
 ('Pit Excavation','Excavate pits to provide working space at tunnel entry points and underground utility connections.','pit-driveway')]
SITE_SVC = [('Site Preparation','Prepare and shape the site for the next phase of construction.','jcb-sunset'),
 ('Foundation Work','Prepare foundation excavations and subgrades for construction.','access-house-wall'),
 ('Grading','Shape and level ground to meet grade and drainage requirements.','trench-pool'),
 ('Water Infrastructure','Support underground construction for water lines and related infrastructure.','plumbing-excavated')]
SERVICES_ALL = UTIL + SITE_SVC
TICKER = ''.join(f'<span>{s[0]}</span><i>●</i>' for s in SERVICES_ALL)  # un grupo; se duplica en el marquee (-50% = un grupo exacto)
GALLERY = [('Residential Trenching','trench-front-yard','Utility trench and yellow caution tape in front of a house','trenching'),
 ('Underground Utilities','pipes-under-slab','White utility pipes secured with metal hangers beneath a slab','utilities'),
 ('Directional Boring','vermeer','Vermeer D20x22 directional boring machine at a job site','equipment'),
 ('Water Line Exposure','waterline','Exposed water pipe and fittings in an earthen trench','utilities'),
 ('Sewer Line Excavation','trench-pool','Open trench alongside a backyard pool and concrete deck','trenching'),
 ('Gas Line Exposure','tunnel-utilities','Several exposed utility lines crossing an underground excavation','utilities'),
 ('Tunneling','tunnel-pipe','White pipe suspended from a metal hanger inside an excavated tunnel','tunneling'),
 ('Access Holes','access-brick','Excavated access hole beside a brick wall, marked with yellow caution tape','tunneling'),
 ('Pit Excavation','pit-driveway','Excavation pit opening beneath a residential driveway','tunneling'),
 ('Hand Trenching','crew-trench','Two crew members working beside a residential trench','trenching'),
 ('Earthmoving','jcb-trench','JCB excavator and worker beside a stone retaining wall','equipment'),
 ('Rock Excavation','rock-excavation','Rocky excavation beside a residential walkway','trenching'),
 ('Pipe Access at a Foundation','access-house-wall','Excavated access opening below the wall of a house','tunneling'),
 ('Exposed Sewer Fitting','sewer-fitting','White pipe fittings and metal hangers in an earthen excavation','utilities'),
 ('Under-Slab Access Opening','slab-opening','Square access opening excavated beside a concrete slab','tunneling'),
 ('Plumbing Beneath a Slab','plumbing-excavated','Exposed white plumbing running through an excavated space','utilities')]

def band():
    return f'''<section class="band"><div class="wrap">
<div><span class="mono">Free estimates</span><h2>Ready to start<br>your project?</h2></div>
<div><p>Tell us what you need and get a free quote. One call puts a JD crew on your site.</p><div class="btns" style="margin-top:18px"><a class="btn btn-dark" href="tel:{PHONE_T}">{I['phone']} Call {PHONE_D}</a><a class="btn btn-dark" href="https://wa.me/{WA}" target="_blank" rel="noopener">{I['wa']} WhatsApp</a></div></div>
</div></section>'''

def contact():
    opts = ''.join(f'<option>{s[0]}</option>' for s in SERVICES_ALL)
    copts = ''.join(f'<option>{c} County</option>' for c in COUNTIES)
    return f'''<section id="contact"><div class="wrap contact">
<div><span class="mono kicker">06 / Contact</span><h2 style="margin-top:14px">Let’s build<br><span class="hl">something solid.</span></h2>
<p class="lead" style="margin-top:18px">Send the details of your job and we’ll get back to you with a free quote.</p>
<div class="info-list">
<a href="tel:{PHONE_T}"><span class="ico">{I['phone']}</span><span><small>Call us</small><b>{PHONE_D}</b></span></a>
<a href="https://wa.me/{WA}" target="_blank" rel="noopener"><span class="ico">{I['wa']}</span><span><small>WhatsApp</small><b>Message the crew</b></span></a>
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

def home():
    pins = [('Dallas', 50, 50, 'hq'), ('Collin', 52, 18, ''), ('Denton', 24, 20, ''), ('Tarrant', 18, 50, ''), ('Rockwall', 80, 40, ''), ('Kaufman', 80, 66, ''), ('Ellis', 50, 84, ''), ('Johnson', 22, 80, '')]
    pinh = ''.join(f'<span class="pin {c}" style="left:{x}%;top:{y}%">{n.upper()}</span>' for n, x, y, c in pins)
    svc = ''.join(f'''<a class="svc reveal" href="/services/#{ {'Trenching':'utility-trenching','Pipe Rehabilitation':'pipe-rehabilitation-repairs'}.get(t, slug(t)) }">{img(i, a, sizes='(min-width:1100px) 25vw, (min-width:700px) 50vw, 100vw')}<span class="arrow">↗</span><div class="in"><span class="no">0{n+1}</span><h3>{t}</h3><p>{d}</p></div></a>''' for n, (t, d, i, a) in enumerate(CORE))
    gal_pick = [GALLERY[0], GALLERY[1], GALLERY[2], GALLERY[9], GALLERY[6]]
    gal = ''.join(f'<a href="/assets/img/{g[1]}-1600.webp" data-lb data-t="{g[0]}" class="{"wide" if k in (0,) else ""}">{img(g[1], g[2], sizes="(min-width:900px) 25vw, 50vw")}<span>{g[0]}</span></a>' for k, g in enumerate(gal_pick))
    return head('JD Excavation | Excavation & Tunneling in Dallas, TX', 'JD Excavation provides excavation, tunneling and underground utility services in Dallas, Texas and surrounding counties. Free quotes: 469 251 6415.', '/', lcp='hero-crew') + header('/') + f'''
<section class="hero" style="padding:0">
<picture>{img('hero-crew', 'JD Excavation supervisor reviewing a trench while crew members dig by hand', sizes='100vw', eager=True)}</picture>
<div class="depth" aria-hidden="true"><span>0 FT</span><span>2 FT</span><span>4 FT</span><span>6 FT</span><span>8 FT</span></div>
<div class="wrap">
<span class="mono kicker">Dallas, Texas · Underground utilities</span>
<h1 style="margin-top:18px"><span class="row">Professional</span><span class="row">Excavation &amp;</span><span class="row hl">Tunneling.</span></h1>
<p class="lead">Safety, Efficiency, Commitment. Reliable excavation, tunneling and underground utility services for commercial and infrastructure projects in Dallas and surrounding areas.</p>
<div class="hero-actions"><a class="btn btn-hv" href="#contact">Request a free quote {I['arrow']}</a><a class="btn btn-ghost" href="tel:{PHONE_T}">{I['phone']} Call {PHONE_D}</a></div>
<div class="coords mono"><span>32.7767° N · 96.7970° W</span><span><b data-count="8" style="font-weight:inherit">8</b> counties served</span><span>Free estimates</span></div>
</div></section>
<div class="ticker" aria-hidden="true"><div class="track"><div class="tk">{TICKER}</div><div class="tk" aria-hidden="true">{TICKER}</div></div></div>

<section class="light" id="about"><div class="wrap about">
<div class="about-img reveal">{img('crew-trench', 'Two JD Excavation crew members working beside a residential trench')}<span class="tag mono">Field crew · Dallas, TX</span></div>
<div><span class="mono kicker">01 / About us</span><h2 style="margin-top:14px">Who we are</h2>
<p class="lead" style="margin-top:18px">JD Excavation provides construction and underground infrastructure services, focusing on safety, efficiency and customer commitment.</p>
<p style="margin-top:14px;color:#4b4d52">From a single access hole under a slab to directional boring across a commercial site, our crews show up equipped, plan the dig, and leave the job clean.</p>
<div class="facts"><div><b>Safety</b><span>focused</span></div><div><b>Project</b><span>commitment</span></div><div><b>Dallas, TX</b><span>service area</span></div></div>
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
<ul class="checks"><li>Slab access points for inspection or repair</li><li>Targeted access holes to specific connections</li><li>Pit excavation at tunnel entry points</li><li>Water, sewer and gas line exposure</li></ul>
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

<section id="area" style="background:var(--graphite)"><div class="wrap area">
<div class="radar reveal" role="img" aria-label="Service area map centered on Dallas with surrounding counties"><span class="sweep"></span>{pinh}</div>
<div><span class="mono kicker">05 / Service area</span><h2 style="margin-top:14px">Serving Dallas<br>&amp; surrounding counties</h2>
<ul class="counties" data-fill>{''.join(f'<li>{c} County</li>' for c in COUNTIES)}</ul>
<p class="mono" style="margin-top:26px;color:var(--mute)">Your project type</p>
<div class="types">{''.join(f'<span>{t}</span>' for t in TYPES)}</div>
</div></div></section>
''' + band() + contact() + footer()

def services():
    def rows(lst, start):
        return ''.join(f'''<article class="srow reveal" id="{slug(t)}">{img(i, t + ' — JD Excavation', sizes='140px', w=800, h=600, thumb=True)}<div><span class="no">{start+n:02d}</span><h3>{t}</h3><p>{d}</p></div></article>''' for n, (t, d, i) in enumerate(lst))
    return head('Excavation & Utility Services in Dallas, TX | JD Excavation', "Explore JD Excavation's directional boring, trenching, excavation, tunneling and underground utility services in Dallas, Texas.", '/services/', lcp='jcb-sunset') + header('/services/') + f'''
<section class="phero">{phero_img('jcb-sunset')}<div class="wrap">
<p class="crumbs mono"><a href="/">Home</a> / Services</p>
<span class="mono kicker">Dallas, Texas</span><h1 style="margin-top:16px">Excavation &amp;<br><span class="hl">underground</span> services</h1>
<p class="lead">Construction and underground utility work for commercial, municipal, and infrastructure projects in the Dallas area.</p>
<div class="hero-actions" style="margin-top:26px"><a class="btn btn-hv" href="/#contact">Request a free quote {I['arrow']}</a><a class="btn btn-ghost" href="tel:{PHONE_T}">{I['phone']} {PHONE_D}</a></div>
</div></section>
<section class="light"><div class="wrap">
<div class="sec-head"><div><span class="mono kicker">A / Excavation and utility work</span><h2 style="margin-top:14px">Utility work</h2></div><span class="mono" style="color:#55575c">11 services</span></div>
<div class="slist" data-fill>{rows(UTIL, 1)}</div>
</div></section>
<div class="strata" aria-hidden="true"></div>
<section><div class="wrap">
<div class="sec-head"><div><span class="mono kicker">B / Site and infrastructure services</span><h2 style="margin-top:14px">Site &amp; infrastructure</h2></div><span class="mono" style="color:var(--mute)">4 services</span></div>
<div class="slist" data-fill>{rows(SITE_SVC, 12).replace('srow reveal','srow reveal dark')}</div>
</div></section>
<section style="padding-top:0"><div class="wrap">
<div class="sec-head"><div><span class="mono kicker">How it works</span><h2 style="margin-top:14px">From call to dig</h2></div></div>
<div class="steps" data-fill><div class="step reveal"><b>Tell us the job</b><p>Call, WhatsApp or send the quote form with the address and type of work.</p></div><div class="step reveal"><b>Free quote</b><p>We review the scope and give you a clear, no-cost estimate.</p></div><div class="step reveal"><b>Safe, on-time work</b><p>Our crew arrives equipped and completes the work safely and on schedule.</p></div></div>
</div></section>
''' + band() + contact() + footer()

# Trabajos recientes (dic 2026): fotos y videos enlazados directamente desde la carpeta compartida de Dropbox del cliente
# (no se guardan en el repo). Si el enlace de Dropbox se revoca o cambia, estos archivos dejan de verse.
# Van con data-src: site.js los carga de 3 en 3 (Dropbox muestra «Link Temporarily Disabled» si recibe ~12+ peticiones simultáneas).
DBX = 'https://www.dropbox.com/scl/fo/oyhaokmmja1j2g55g8eww/AD6A43brCnrXoLUOWhkWYJ8?rlkey=6xheruix298rofws4l93zinmv&raw=1&preview='
# (tipo, archivo url-encoded, título, alt/aria, categorías extra, ancho, alto)
RECENT = [
 ('v','WhatsApp%20Video%202026-12-09%20at%209.52.05%20AM.mp4','Trenching Along a Fence Line','Video of a fresh utility trench dug through a lawn along a backyard fence','trenching',576,1024),
 ('i','WhatsApp%20Image%202026-12-09%20at%209.52.11%20AM.jpeg','Front Yard Utility Trench','Utility trench across a front yard, fenced off with orange safety netting and caution tape','trenching',1024,768),
 ('i','WhatsApp%20Image%202026-12-09%20at%209.52.16%20AM.jpeg','Protected Trench Work Zone','Open trench and excavated soil in a residential yard with orange safety fencing and pipe sections','trenching',1024,768),
 ('v','WhatsApp%20Video%202026-12-09%20at%2010.02.11%20AM.mp4','Front Yard Excavation','Video walkthrough of an excavation job in the front yard of a single-story home','trenching',576,1024),
 ('v','WhatsApp%20Video%202026-12-09%20at%2010.02.22%20AM.mp4','Commercial Site Excavation','Video of a skid steer working behind orange safety fencing at a commercial building','equipment',576,1024),
 ('i','WhatsApp%20Image%202026-12-09%20at%2010.01.53%20AM.jpeg','Slab Access Cut','Square access opening cut into a concrete patio slab beside a brick wall','tunneling',768,1024),
 ('i','WhatsApp%20Image%202026-12-09%20at%2010.02.18%20AM.jpeg','Trench Beside an Apartment Building','Narrow trench along an apartment building walkway, covered with black plastic and orange safety netting','trenching',768,1024),
 ('i','WhatsApp%20Image%202026-12-09%20at%2010.01.54%20AM.jpeg','Slab Restoration','Freshly patched concrete slab with pipe cleanout caps beside a brick column','tunneling',768,1024),
 ('i','WhatsApp%20Image%202026-12-09%20at%2010.01.58%20AM.jpeg','Under-Slab Plumbing Trench','White PVC plumbing installed in a trench cut through a commercial concrete floor','utilities',768,1024),
 ('i','WhatsApp%20Image%202026-12-09%20at%2010.02.17%20AM.jpeg','Apartment Utility Excavation','Excavated soil covered with black plastic beside an apartment building entrance','trenching',1024,768),
 ('i','WhatsApp%20Image%202026-12-09%20at%209.52.16%20AM%20%281%29.jpeg','Sewer Line Trench','Deep trench running across a front yard toward a brick house, with caution tape and a plywood cover','trenching',768,1024),
 ('i','WhatsApp%20Image%202026-12-09%20at%209.52.16%20AM%20%283%29.jpeg','Interior Slab Trenching','Worker inside a building where several trenches have been cut through the concrete floor around PVC pipe stubs','utilities',768,1024),
 ('i','WhatsApp%20Image%202026-12-09%20at%209.52.16%20AM%20%282%29.jpeg','Trench to the House','Long open trench leading to the front door of a brick home, marked with caution tape','trenching',768,1024),
 ('i','WhatsApp%20Image%202026-12-09%20at%209.52.16%20AM%20%284%29.jpeg','Pipe Laid in a Trench','White pipe laid at the bottom of a narrow trench through a lawn','utilities',768,1024),
 ('i','WhatsApp%20Image%202026-12-09%20at%209.52.16%20AM%20%285%29.jpeg','Yard Line Replacement','Open trench with exposed white pipe next to a sidewalk, marked with caution tape','utilities',768,1024),
 ('i','WhatsApp%20Image%202026-12-09%20at%209.52.16%20AM%20%287%29.jpeg','Conduit Trench','Narrow trench with gray pipe running through a residential yard next to a sidewalk','utilities',576,1024),
 ('i','WhatsApp%20Image%202026-12-09%20at%2010.02.17%20AM%20%281%29.jpeg','Apartment Walkway Trench','Trench along an apartment complex walkway, marked with yellow caution tape','trenching',768,1024)]

def recent_item(k, f, t, a, c, w, h):
    u = html.escape(DBX + f)
    if k == 'v':
        return (f'<a href="{u}" data-lb data-v data-t="{html.escape(t)}" data-c="recent {c}" class="vcard" aria-label="Play video: {html.escape(a)}">'
                f'<video data-src="{u}#t=0.1" muted playsinline preload="metadata" disablepictureinpicture tabindex="-1" aria-hidden="true" width="{w}" height="{h}"></video>'
                f'<i class="play" aria-hidden="true"></i><span>{html.escape(t)} · Video</span></a>')
    return (f'<a href="{u}" data-lb data-t="{html.escape(t)}" data-c="recent {c}"><img data-src="{u}" alt="{html.escape(a)}" loading="lazy" decoding="async" width="{w}" height="{h}"><span>{html.escape(t)}</span></a>')

def projects():
    cats = [('all','All'),('recent','Recent work'),('trenching','Trenching'),('utilities','Utilities'),('tunneling','Tunneling & access'),('equipment','Equipment')]
    fb = ''.join(f'<button type="button" data-f="{k}" aria-pressed="{str(k=="all").lower()}">{v}</button>' for k, v in cats)
    items = ''.join(f'<a href="/assets/img/{i}-1600.webp" data-lb data-t="{t}" data-c="{c}"><img src="/assets/img/{i}-800.webp" srcset="/assets/img/{i}-400.webp 400w, /assets/img/{i}-800.webp 800w" sizes="(min-width:1100px) 25vw, (min-width:700px) 33vw, 50vw" alt="{html.escape(a)}" loading="lazy" decoding="async" width="800" height="1000"><span>{t}</span></a>' for t, i, a, c in GALLERY)
    items = ''.join(recent_item(*r) for r in RECENT) + items
    total = len(RECENT) + len(GALLERY)
    return head('Excavation Projects in Dallas, TX | JD Excavation', 'Explore photos of residential trenching, underground utilities, tunneling and directional boring projects by JD Excavation in Dallas, Texas.', '/projects/', lcp='vermeer') + header('/projects/') + f'''
<section class="phero">{phero_img('vermeer')}<div class="wrap">
<p class="crumbs mono"><a href="/">Home</a> / Projects</p>
<span class="mono kicker">Dallas, Texas</span><h1 style="margin-top:16px">Our <span class="hl">projects</span></h1>
<p class="lead">Explore photos of residential trenching, underground utilities, and directional boring.</p>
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
        robots='noindex,nofollow', lcp='jcb-sunset',
    ) + header('') + f"""
<section class="phero">{phero_img('jcb-sunset')}<div class="wrap">
<p class="crumbs mono"><a href="/">Home</a> / Page not found</p>
<span class="mono kicker">404</span>
<h1 style="margin-top:16px">Page <span class="hl">not found</span></h1>
<p class="lead">The page you are looking for could not be found. It may have been moved, or the link may be incorrect.</p>
<div class="hero-actions" style="margin-top:26px">
<a class="btn btn-hv" href="/">Home {I['arrow']}</a>
<a class="btn btn-ghost" href="/services/">Services</a>
<a class="btn btn-ghost" href="/projects/">Projects</a>
<a class="btn btn-ghost" href="tel:{PHONE_T}">{I['phone']} Call {PHONE_D}</a>
</div>
</div></section>
""" + band() + contact() + footer()

def write_favicon():
    from PIL import Image
    src = os.path.join(OUT, 'assets', 'img', 'favicon.png')
    dst = os.path.join(OUT, 'favicon.ico')
    im = Image.open(src).convert('RGBA')
    im.save(dst, format='ICO', sizes=[(32, 32), (48, 48)])

def fix_sizes(s):
    return s

import datetime
LASTMOD = datetime.date.today().isoformat()
pages = {'index.html': home(), 'services/index.html': services(), 'projects/index.html': projects(), '404.html': not_found()}
for p, h in pages.items():
    path = os.path.join(OUT, p); os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8', newline='\n').write(h)
open(os.path.join(OUT, 'robots.txt'), 'w', encoding='utf-8', newline='\n').write(('User-agent: *\nAllow: /\nSitemap: ' + SITE + '/sitemap.xml\n') if INDEX else 'User-agent: *\nDisallow: /\n')
open(os.path.join(OUT, 'sitemap.xml'), 'w', encoding='utf-8', newline='\n').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{SITE}{u}</loc><lastmod>{LASTMOD}</lastmod></url>' for u in ['/', '/services/', '/projects/']) + '</urlset>\n')
write_favicon()
print('built', list(pages), '+ favicon.ico')
