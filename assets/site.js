(()=>{const WA='14692516415',MAIL='info@jdexcavations.com';
const mb=document.querySelector('.menu-btn'),dr=document.querySelector('.drawer');
mb&&mb.addEventListener('click',()=>{const o=dr.classList.toggle('open');mb.setAttribute('aria-expanded',o)});
window.__mo=1;const H=document.documentElement,anim=H.classList.contains('anim');
// stagger indexes
const idx=(sel)=>document.querySelectorAll(sel).forEach(p=>[...p.children].forEach((c,i)=>c.style.setProperty('--d',Math.min(i,8))));
idx('.hero .wrap');idx('.phero .wrap');idx('.depth');document.querySelectorAll('.hero h1 .row').forEach((r,i)=>r.style.setProperty('--d',i+1));
// tag scroll-reveal targets
const T='.sec-head,.lead:not(.hero .lead):not(.phero .lead),.pillar,.svc,.eq,.gal>a,.masonry>a,.srow,.step,.counties li,.types span,.info-list>*,.f-grid>*,.facts>div,.checks li,.band .wrap>*,.card,.about-img,.vid,.radar';
const G='.pillars,.svc-grid,.equip,.gal,.masonry,.slist,.steps,.counties,.types,.info-list,.f-grid,.facts,.checks,.band .wrap';
if(anim){document.querySelectorAll(T).forEach(el=>{if(!el.closest('.hero,.phero'))el.classList.add('rv')});
document.querySelectorAll(G).forEach(g=>[...g.children].forEach((c,i)=>c.style.setProperty('--d',Math.min(i,8))));
document.querySelectorAll('section h2').forEach(h=>{if(!h.closest('.hero,.phero'))h.classList.add('rv-t')});}
const count=el=>{const n=+el.dataset.count;if(!anim||!n){return}const t0=performance.now(),D=900;const step=t=>{const k=Math.min(1,(t-t0)/D);el.textContent=Math.round(n*(1-Math.pow(1-k,3)));if(k<1)requestAnimationFrame(step)};el.textContent='0';requestAnimationFrame(step)};
const show=el=>{el.classList.add('in');el.querySelectorAll&&el.querySelectorAll('[data-count]').forEach(count);if(el.matches('[data-count]'))count(el)};
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting||e.boundingClientRect.top<0){show(e.target);io.unobserve(e.target)}}),{threshold:.1,rootMargin:'0px 0px -6% 0px'});
document.querySelectorAll('.reveal,.rv,.rv-t,.strata,.band,[data-count]').forEach(el=>io.observe(el));
// failsafe: at page bottom reveal everything left
addEventListener('scroll',()=>{if(innerHeight+scrollY>=document.body.scrollHeight-4)document.querySelectorAll('.reveal:not(.in),.rv:not(.in),.rv-t:not(.in),.strata:not(.in),.band:not(.in)').forEach(el=>el.classList.add('in'))},{passive:true});
// ticker runs only while on screen
const tk=document.querySelector('.ticker');if(tk)new IntersectionObserver(es=>es.forEach(e=>tk.classList.toggle('on',e.isIntersecting))).observe(tk);
// header solid on scroll
const hd=document.querySelector('.hdr');const hs=()=>hd&&hd.classList.toggle('scrolled',scrollY>12);hs();addEventListener('scroll',hs,{passive:true});
// form
const f=document.getElementById('quote');
if(f){const msg=()=>{const d=new FormData(f);return `Hi JD Excavation, I'd like a free quote.\n\nName: ${d.get('name')||''}\nPhone: ${d.get('phone')||''}\nService: ${d.get('service')||''}\nCounty: ${d.get('county')||''}\nDetails: ${d.get('message')||''}`};
f.addEventListener('submit',e=>{e.preventDefault();if(!f.reportValidity())return;window.open(`https://wa.me/${WA}?text=${encodeURIComponent(msg())}`,'_blank','noopener')});
const em=document.getElementById('send-email');em&&em.addEventListener('click',()=>{if(!f.reportValidity())return;location.href=`mailto:${MAIL}?subject=${encodeURIComponent('Free quote request')}&body=${encodeURIComponent(msg())}`})}
// filters
const fb=document.querySelectorAll('.filters button'),items=document.querySelectorAll('.masonry a');
fb.forEach(b=>b.addEventListener('click',()=>{fb.forEach(x=>x.setAttribute('aria-pressed',x===b));const c=b.dataset.f;let k=0;items.forEach(i=>{i.hidden=!(c==='all'||i.dataset.c===c);i.classList.remove('swap','rv');i.classList.add('in');if(!i.hidden&&anim){i.style.setProperty('--d',Math.min(k++,8));void i.offsetWidth;i.classList.add('swap')}})}));
// lightbox
const lb=document.querySelector('.lb');if(lb){const li=lb.querySelector('img'),lp=lb.querySelector('p');
document.querySelectorAll('[data-lb]').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();li.src=a.href;li.alt=a.querySelector('img').alt;lp.textContent=a.dataset.t||'';lb.classList.add('open')}));
const close=()=>lb.classList.remove('open');lb.addEventListener('click',e=>{if(e.target!==li)close()});addEventListener('keydown',e=>e.key==='Escape'&&close())}
// fill last row: last visible item spans the remaining columns
const fill=()=>document.querySelectorAll('[data-fill]').forEach(g=>{const cs=getComputedStyle(g);if(cs.display!=='grid')return;const cols=cs.gridTemplateColumns.split(' ').filter(Boolean).length;
const kids=[...g.children].filter(k=>!k.hidden);kids.forEach(k=>{k.classList.remove('fill-end');k.style.removeProperty('--fill-span')});if(cols<2||!kids.length)return;
const r=kids.length%cols;if(r){const last=kids[kids.length-1];last.classList.add('fill-end');last.style.setProperty('--fill-span',`span ${cols-r+1}`)}});
fill();addEventListener('resize',fill);fb.forEach(b=>b.addEventListener('click',fill));
document.querySelectorAll('[data-year]').forEach(n=>n.textContent=new Date().getFullYear());
})();
