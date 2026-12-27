/* Trang đặt lịch: đổi cách gặp, nút dính đáy trên điện thoại, đo lượt bấm */
(()=>{const $=id=>document.getElementById(id);
const GA=location.hostname==='txhieu.com'?'G-9KWXJFJQ6B':'';
window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}
if(GA){const s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+GA;document.head.appendChild(s);gtag('js',new Date());gtag('config',GA)}
document.addEventListener('click',e=>{const a=e.target.closest('[data-ev]');if(a&&GA)gtag('event',a.dataset.ev,{place:a.dataset.place||'',lang:document.documentElement.lang})});
const os=[...document.querySelectorAll('.bk-opt')];
os.forEach(o=>o.addEventListener('click',()=>os.forEach(x=>{const on=x===o;x.setAttribute('aria-pressed',on);$(x.getAttribute('aria-controls')).hidden=!on})));
const dk=$('bk-dock'),vis={};
const upd=()=>{const on=!vis['bk-top']&&!vis['chon-gio']&&!vis['bk-foot'];dk.classList.toggle('show',on);dk.setAttribute('aria-hidden',!on);dk.querySelector('a').tabIndex=on?0:-1};
const io=new IntersectionObserver(es=>{es.forEach(x=>vis[x.target.id]=x.isIntersecting);upd()});
['bk-top','chon-gio','bk-foot'].forEach(i=>io.observe($(i)))})();
