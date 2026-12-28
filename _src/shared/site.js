{
const $=id=>document.getElementById(id);
document.documentElement.classList.add('js');

/* Cấu hình: GA4 và Google Form */
const cfg={};
($('cau-hinh')?.textContent||'').split('\n').forEach(l=>{const i=l.indexOf(':');if(i<0)return;cfg[l.slice(0,i).trim().toLowerCase()]=l.slice(i+1).trim()});
const FORM=/^https:\/\/(docs\.google\.com\/forms|forms\.gle)\//.test(cfg.form||'')?cfg.form:'';
if(FORM)document.querySelectorAll('.js-form').forEach(a=>a.href=FORM);
const GA=/^G-[A-Z0-9]{6,}$/.test(cfg.ga4||'')?cfg.ga4:'';
window.dataLayer=window.dataLayer||[];
const gtag=function(){dataLayer.push(arguments)};
if(GA){const sc=document.createElement('script');sc.async=true;sc.src='https://www.googletagmanager.com/gtag/js?id='+GA;document.head.appendChild(sc);gtag('js',new Date());gtag('config',GA)}
const track=(name,params)=>{if(GA)gtag('event',name,params||{})};
document.addEventListener('click',e=>{const a=e.target.closest('[data-ev]');if(!a)return;track(a.dataset.ev,{place:a.dataset.place||a.closest('section,header,nav,.dock')?.id||'',lang:document.documentElement.lang,link_url:a.href||''})});
let evReady=false;setTimeout(()=>evReady=true,800);
document.querySelectorAll('details.x').forEach(d=>d.addEventListener('toggle',()=>{if(d.open&&evReady)track('section_expand',{section:(d.closest('section')?.id||''),label:(d.querySelector('summary')?.innerText||'').trim().slice(0,80)})}));

/* Ngôn ngữ */
const setLang=l=>{document.documentElement.dataset.lang=l;document.documentElement.lang=l;['vi','en'].forEach(x=>$('l-'+x).setAttribute('aria-pressed',String(x===l)));try{localStorage.setItem('lang',l)}catch(e){}};
let saved='vi';try{saved=localStorage.getItem('lang')||'vi'}catch(e){}
if(location.hash==='#en')saved='en';
setLang(saved==='en'?'en':'vi');
document.querySelector('.lang').addEventListener('click',e=>{const b=e.target.closest('button');if(b){setLang(b.dataset.l);track('language_change',{lang:b.dataset.l})}});

/* Menu ẩn khi cuộn xuống, hiện khi cuộn lên; cụm liên hệ hiện khi cuộn xuống */
const nav=$('nav'),dock=$('dock'),hero=$('top');
const setNavH=()=>{if(!nav.classList.contains('compact'))document.documentElement.style.setProperty('--navh',nav.offsetHeight+'px')};setNavH();addEventListener('resize',setNavH,{passive:true});if(window.ResizeObserver)new ResizeObserver(setNavH).observe(nav);
let lastY=scrollY,dir='up',contactSeen=false;
const updDock=()=>{const on=dir==='down'&&scrollY>hero.offsetHeight*.6&&!contactSeen;dock.classList.toggle('show',on);dock.setAttribute('aria-hidden',String(!on));dock.querySelectorAll('a').forEach(a=>a.tabIndex=on?0:-1)};
new IntersectionObserver(es=>{contactSeen=es[0].isIntersecting;updDock()}).observe($('lien-he'));
addEventListener('scroll',()=>{const y=scrollY;if(y>lastY+6&&y>120){dir='down'}else if(y<lastY-6||y<=120){dir='up'}nav.classList.toggle('compact',y>120);lastY=y;updDock()},{passive:true});

/* Ảnh: đặt file cùng tên cạnh index.html thì ảnh tự hiện */
const pos={};
($('vi-tri-anh')?.textContent||'').split('\n').forEach(line=>{const i=line.indexOf(':');if(i<0)return;const f=line.slice(0,i).trim().toLowerCase();const w=line.slice(i+1).normalize('NFC').toLowerCase();let h='center',v='center';if(w.includes('trái'))h='left';if(w.includes('phải'))h='right';if(w.includes('trên'))v='top';if(w.includes('dưới'))v='bottom';if(f)pos[f]=h+' '+v});
document.querySelectorAll('.ph[data-src]').forEach(f=>{const img=new Image();img.alt=f.dataset.alt||'';img.style.objectPosition=pos[f.dataset.src.toLowerCase()]||'center center';img.onload=()=>f.prepend(img);img.src=f.dataset.src;});
}
