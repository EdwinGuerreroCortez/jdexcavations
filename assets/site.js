(()=>{const WA='14692516415',MAIL='info@jdexcavations.com';
const mb=document.querySelector('.menu-btn'),dr=document.querySelector('.drawer');
mb&&mb.addEventListener('click',()=>{const o=dr.classList.toggle('open');mb.setAttribute('aria-expanded',o)});
window.__mo=1;const H=document.documentElement,anim=H.classList.contains('anim');
const themeButton = document.querySelector('.theme-btn');
const themeColor = document.querySelector('meta[name="theme-color"]');
if (themeButton) {
  const applyTheme = (isLight) => {
    H.dataset.theme = isLight ? 'light' : 'dark';
    themeButton.setAttribute('aria-pressed', String(isLight));
    themeColor.content = isLight ? '#f8f5ee' : '#0f1012';
  };

  applyTheme(H.dataset.theme === 'light');
  themeButton.hidden = false;
  themeButton.addEventListener('click', () => {
    applyTheme(H.dataset.theme !== 'light');
    try {
      localStorage.setItem('jd-theme', H.dataset.theme);
    } catch {
      // The toggle still works on the current page when storage is unavailable.
    }
  });
  window.addEventListener('storage', (event) => {
    if (event.key === 'jd-theme' || event.key === null) {
      applyTheme(event.newValue === 'light');
    }
  });
}
// stagger indexes
const idx=(sel)=>document.querySelectorAll(sel).forEach(p=>[...p.children].forEach((c,i)=>c.style.setProperty('--d',Math.min(i,8))));
idx('.hero .wrap');idx('.phero .wrap');idx('.depth');
document.querySelectorAll('.hero h1 .row').forEach((row,index)=>row.style.setProperty('--d',index));
// tag scroll-reveal targets
const T='.lead:not(.hero .lead):not(.phero .lead),.svc,.eq,.gal>a,.masonry>a,.srow,.step,.counties li,.types span,.info-list>*,.f-grid>*,.facts>div,.checks li,.band .wrap>:last-child,.card,.about-img,.vid,.radar';
if(anim){
  document.querySelectorAll(T).forEach(el=>{if(!el.closest('.hero,.phero'))el.classList.add('rv')});
  idx('.svc-grid,.equip,.gal,.masonry,.slist,.steps,.counties,.types,.info-list,.f-grid,.facts,.checks,.band .wrap');
}
const count=el=>{const n=+el.dataset.count;if(!anim||!n){return}const t0=performance.now(),D=900;const step=t=>{const k=Math.min(1,(t-t0)/D);el.textContent=Math.round(n*(1-Math.pow(1-k,3)));if(k<1)requestAnimationFrame(step)};el.textContent='0';requestAnimationFrame(step)};
if(anim&&'IntersectionObserver' in window){
  const io=new IntersectionObserver(entries=>entries.forEach(({isIntersecting,target})=>{
    if(!isIntersecting)return;
    target.classList.add('in');
    if(target.matches('[data-count]'))count(target);
    io.unobserve(target);
  }),{threshold:.15});
  document.querySelectorAll('.reveal,.rv,.strata,.band,[data-count],section :is(h1,h2,h3)').forEach(el=>io.observe(el));
  const ticker=document.querySelector('.ticker');
  if(ticker)new IntersectionObserver(entries=>entries.forEach(({isIntersecting})=>ticker.classList.toggle('on',isIntersecting))).observe(ticker);
}
// header solid on scroll
const hd=document.querySelector('.hdr');const hs=()=>hd&&hd.classList.toggle('scrolled',scrollY>12);hs();addEventListener('scroll',hs,{passive:true});
// form
const f=document.getElementById('quote');
if(f){const msg=()=>{const d=new FormData(f);return `Hi JD Excavation, I'd like a free quote.\n\nName: ${d.get('name')||''}\nPhone: ${d.get('phone')||''}\nService: ${d.get('service')||''}\nCounty: ${d.get('county')||''}\nDetails: ${d.get('message')||''}`};
f.addEventListener('submit',e=>{e.preventDefault();if(!f.reportValidity())return;window.open(`https://wa.me/${WA}?text=${encodeURIComponent(msg())}`,'_blank','noopener')});
const em=document.getElementById('send-email');em&&em.addEventListener('click',()=>{if(!f.reportValidity())return;location.href=`mailto:${MAIL}?subject=${encodeURIComponent('Free quote request')}&body=${encodeURIComponent(msg())}`})}
// filters
const fb=document.querySelectorAll('.filters button'),items=document.querySelectorAll('.masonry a');
fb.forEach(b=>b.addEventListener('click',()=>{
  fb.forEach(x=>x.setAttribute('aria-pressed',x===b));
  const category=b.dataset.f;
  const visible=[];
  items.forEach(item=>{
    item.hidden=category!=='all'&&item.dataset.c!==category;
    item.classList.remove('swap','rv');
    if(!item.hidden)visible.push(item);
  });
  if(anim&&visible.length){
    void visible[0].offsetWidth;
    visible.forEach((item,index)=>{
      item.style.setProperty('--d',Math.min(index,8));
      item.classList.add('swap');
    });
  }
}));
// lightbox
const lb=document.querySelector('.lb');if(lb){const li=lb.querySelector('img'),lp=lb.querySelector('p');
document.querySelectorAll('[data-lb]').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();li.src=a.href;li.alt=a.querySelector('img').alt;lp.textContent=a.dataset.t||'';lb.classList.add('open')}));
const close=()=>lb.classList.remove('open');lb.addEventListener('click',e=>{if(e.target!==li)close()});addEventListener('keydown',e=>e.key==='Escape'&&close())}
// Fill the remaining space in the last row.
const fill = () => document.querySelectorAll('[data-fill]').forEach(grid => {
  const cards = [...grid.children];
  // A span from a wider layout can create implicit columns after a resize.
  for (const card of cards) {
    card.classList.remove('fill-end');
    card.style.removeProperty('--fill-span');
  }

  const style = getComputedStyle(grid);
  if (style.display !== 'grid') return;
  const columns = style.gridTemplateColumns.split(' ').filter(Boolean).length;
  if (columns < 2) return;

  const visible = cards.filter(card => !card.hidden);
  const remainder = visible.length % columns;
  if (remainder === 0) return;

  const last = visible[visible.length - 1];
  last.classList.add('fill-end');
  last.style.setProperty('--fill-span', `span ${columns - remainder + 1}`);
});
fill();addEventListener('resize',fill);fb.forEach(b=>b.addEventListener('click',fill));
document.querySelectorAll('[data-year]').forEach(n=>n.textContent=new Date().getFullYear());
})();
