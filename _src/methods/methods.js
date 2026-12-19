<script>
(()=>{const $=id=>document.getElementById(id);
const cfg={};($('cau-hinh')?.textContent||'').split('\n').forEach(l=>{const i=l.indexOf(':');if(i<0)return;cfg[l.slice(0,i).trim().toLowerCase()]=l.slice(i+1).trim()});
const FORM=/^https:\/\/(docs\.google\.com\/forms|forms\.gle)\//.test(cfg.form||'')?cfg.form:'';
if(FORM)document.querySelectorAll('.js-form').forEach(a=>a.href=FORM);
const GA=/^G-[A-Z0-9]{6,}$/.test(cfg.ga4||'')?cfg.ga4:'';
window.dataLayer=window.dataLayer||[];const gtag=function(){dataLayer.push(arguments)};
if(GA){const sc=document.createElement('script');sc.async=true;sc.src='https://www.googletagmanager.com/gtag/js?id='+GA;document.head.appendChild(sc);gtag('js',new Date());gtag('config',GA)}
const track=(n,p)=>{if(GA)gtag('event',n,p||{})};
const pg=document.body.dataset.page||'methods';
document.addEventListener('click',e=>{const a=e.target.closest('[data-ev]');if(!a)return;track(a.dataset.ev,{place:a.dataset.place||pg,lang:document.documentElement.lang,link_url:a.href||''})});
document.querySelectorAll('details.x').forEach(d=>d.addEventListener('toggle',()=>{if(d.open)track('section_expand',{section:pg,label:(d.querySelector('summary')?.innerText||'').trim().slice(0,80)})}));
const nav=$('nav');const setNavH=()=>{if(!nav.classList.contains('compact'))document.documentElement.style.setProperty('--navh',nav.offsetHeight+'px')};setNavH();addEventListener('resize',setNavH,{passive:true});if(window.ResizeObserver)new ResizeObserver(setNavH).observe(nav);
addEventListener('scroll',()=>{nav.classList.toggle('compact',scrollY>120);nav.classList.toggle('scrolled',scrollY>4)},{passive:true});
const seen=new Set(),tm={};const io=new IntersectionObserver(es=>es.forEach(x=>{const id=x.target.id;if(x.isIntersecting){if(!seen.has(id)&&!tm[id])tm[id]=setTimeout(()=>{seen.add(id);track('framework_view',{framework:id,page:pg})},1500)}else{clearTimeout(tm[id]);tm[id]=0}}),{threshold:.35});
document.querySelectorAll('article.fw').forEach(a=>io.observe(a));
/* Pop-up cho mục nhỏ */
const dlg=$('pop');if(dlg){const box=dlg.querySelector('.pop-c');
document.addEventListener('click',e=>{const a=e.target.closest('a.pop');if(!a||!dlg.showModal)return;const t=document.getElementById(a.dataset.tpl);if(!t)return;e.preventDefault();box.replaceChildren(t.content.cloneNode(true));dlg.showModal();dlg.scrollTop=0;track('popup_open',{item:a.dataset.tpl,page:pg})});
dlg.querySelector('.pop-x').addEventListener('click',()=>dlg.close());dlg.addEventListener('click',e=>{if(e.target===dlg)dlg.close()})}
/* Nhịp chăm sóc: đặt chấm theo thang log ngày */
const pos=d=>Math.log(1+Math.max(0,d))/Math.log(366)*100;
document.querySelectorAll('.cad [data-d]').forEach(el=>{el.style.left=(3+pos(parseFloat(el.dataset.d))*0.92)+'%'});
/* Mô hình tính phễu: ngược từ mục tiêu hoặc xuôi từ ngân sách */
const c=$('calc');if(c){const en=document.documentElement.lang==='en';const nf=(v,d=0)=>v.toLocaleString(en?'en-US':'vi-VN',{maximumFractionDigits:d,minimumFractionDigits:d});
const ST=['msgs','qmsgs','phones','qphones','book','checkin','acases'];
const NAME=en?{msgs:'messages',qmsgs:'quality messages',phones:'numbers',qphones:'quality numbers',book:'bookings',checkin:'check-ins',acases:'ad-sourced cases'}:{msgs:'tin nhắn',qmsgs:'tin nhắn chất lượng',phones:'số',qphones:'số chất lượng',book:'booking',checkin:'người đến cửa',acases:'ca chốt từ quảng cáo'};
const money=vnd=>{if(!isFinite(vnd)||vnd<=0)return '–';return vnd<1e6?(en?'VND '+nf(Math.round(vnd/1e3))+'k':nf(Math.round(vnd/1e3))+' ngàn'):(en?'VND '+nf(vnd/1e6,vnd<1e7?1:0)+'M':nf(vnd/1e6,vnd<1e7?1:0)+' triệu')};
const qs=new URLSearchParams(location.search);['rev','bill','cpp'].forEach(x=>{const v=parseFloat(qs.get(x));if(isFinite(v)&&v>=0)c.querySelector('[data-k='+x+']').value=v});const sa=c.querySelector('[data-s=a]'),sb=c.querySelector('[data-s=b]');sa.value='qphones';sb.value='checkin';
const run=()=>{const g=k=>Math.max(0,parseFloat(c.querySelector('[data-k='+k+']').value)||0);const pc=k=>Math.max(Math.min(g(k),100),.01)/100;
const mode=c.querySelector('[name=mode]:checked').value,basis=c.querySelector('[name=basis]:checked').value;
const show={rev:mode==='back',bud:mode==='fwd'||basis==='bud',cpp:mode==='fwd'||basis==='cpp'};
c.querySelectorAll('[data-show]').forEach(e=>e.hidden=!show[e.dataset.show]);c.querySelector('.ibasis').hidden=mode!=='back';
const bill=Math.max(g('bill'),.01),ads=Math.min(g('ads'),100)/100;
const r={close:pc('close'),show:pc('show'),bk:pc('bk'),qp:pc('qp'),m2p:pc('m2p'),qm:pc('qm')};
let o,budget;
if(mode==='back'){const cases=Math.ceil(g('rev')/bill),acases=Math.ceil(cases*ads),checkin=Math.ceil(acases/r.close),book=Math.ceil(checkin/r.show),qphones=Math.ceil(book/r.bk);
o={cases,acases,checkin,book,qphones};budget=basis==='bud'?g('bud'):qphones*g('cpp')/1000}
else{budget=g('bud');const cpp=Math.max(g('cpp'),.01),qphones=Math.floor(budget*1000/cpp),book=Math.floor(qphones*r.bk),checkin=Math.floor(book*r.show),acases=Math.floor(checkin*r.close),cases=ads>0?Math.round(acases/ads):acases;
o={cases,acases,checkin,book,qphones}}
o.rcases=Math.max(0,o.cases-o.acases);o.phones=Math.ceil(o.qphones/r.qp);o.qmsgs=Math.ceil(o.phones/r.m2p);o.msgs=Math.ceil(o.qmsgs/r.qm);
const roas=budget>0?o.acases*bill/budget:0,vnd=budget*1e6,cost=k=>o[k]>0?vnd/o[k]:NaN;
for(const k in o)c.querySelectorAll('[data-o='+k+']').forEach(e=>e.textContent=nf(o[k]));
c.querySelectorAll('[data-c]').forEach(e=>e.textContent=money(cost(e.dataset.c)));c.querySelectorAll('.fx [data-c]').forEach(e=>e.textContent+=(en?' each':' / lượt'));
c.querySelector('[data-o=roas]').textContent=nf(roas,1);
const mo=c.querySelector('[data-o=money]'),ml=c.querySelector('[data-l=money]'),cl=c.querySelector('[data-l=cases]');
if(mode==='back'){cl.textContent=en?'Total cases needed':'Tổng số ca cần';
if(basis==='bud'){mo.textContent=money(o.qphones?vnd/o.qphones:NaN);ml.textContent=en?'Allowed cost per quality number':'Chi phí 1 số chất lượng cho phép'}else{mo.textContent=nf(Math.round(budget));ml.textContent=en?'Ad budget needed (VND M)':'Ngân sách quảng cáo cần (triệu)'}}
else{cl.textContent=en?'Expected cases':'Số ca dự kiến';mo.textContent=nf(Math.round(o.cases*bill));ml.textContent=en?'Expected revenue (VND M)':'Doanh thu dự kiến (triệu)'}
const rate={qmsgs:r.qm,phones:r.m2p,qphones:r.qp,book:r.bk,checkin:r.show};
c.querySelectorAll('[data-r]').forEach(e=>{const k=e.dataset.r;e.textContent=rate[k]?nf(rate[k]*100)+(en?'% of stage above':'% tầng trên'):(en?'starting point':'điểm đầu phễu')});
c.querySelectorAll('[data-t]').forEach(e=>{const k=e.dataset.t,p=o.msgs?100*o[k]/o.msgs:0;e.textContent=nf(p,p<10&&p>0?1:0)+(en?'% of messages':'% tổng tin nhắn')});
const mx=Math.max(o.msgs,1);c.querySelectorAll('.fr').forEach(row=>{const k=row.querySelector('[data-o]').dataset.o;row.querySelector('.ft i').style.width=Math.max(8,100*Math.pow(o[k]/mx,.4))+'%'});
const fa=c.querySelector('.fa'),fb=c.querySelector('.fb');fa.style.flexGrow=Math.max(o.acases,1);fb.style.flexGrow=Math.max(o.rcases,0.0001);fb.style.display=o.rcases?'':'none';
let a=sa.value,b=sb.value;if(ST.indexOf(a)>ST.indexOf(b))[a,b]=[b,a];
const P=k=>c.querySelector('[data-p='+k+']');
if(a===b){P('rate').textContent='100%';P('cost').textContent=money(cost(b));P('mult').textContent='×1';P('say').textContent=en?'Pick two different stages.':'Chọn hai tầng khác nhau.'}
else{const rt=o[a]?o[b]/o[a]:0;P('rate').textContent=nf(rt*100,rt<.1?1:0)+'%';P('cost').textContent=money(cost(b));P('mult').textContent='×'+nf(o[b]?o[a]/o[b]:0,1);
P('say').textContent=en?'Out of every 100 '+NAME[a]+', about '+nf(rt*100,rt<.1?1:0)+' become '+NAME[b]+'.':'Cứ 100 '+NAME[a]+' thì có khoảng '+nf(rt*100,rt<.1?1:0)+' '+NAME[b]+'.'}
P('costl').textContent=(en?'Cost per ':'Chi phí 1 ')+NAME[b].replace(/s$/,'')};
c.addEventListener('input',run);c.addEventListener('change',run);run();
/* Bản gọn trên trang công cụ: 3 ô nhập dùng chung với bản đầy đủ, tỷ lệ lấy từ bản đầy đủ */
const gn=$('gon');if(gn){const gq=k=>gn.querySelector('[data-g='+k+']'),fk=k=>c.querySelector('[data-k='+k+']');
const gupd=()=>{const v=k=>Math.max(0,parseFloat(fk(k).value)||0),pc=k=>Math.max(Math.min(v(k),100),.01)/100;const bill=Math.max(v('bill'),.01),ads=Math.min(v('ads'),100)/100;
const cases=Math.ceil(v('rev')/bill),acases=Math.ceil(cases*ads),checkin=Math.ceil(acases/pc('close')),book=Math.ceil(checkin/pc('show')),qphones=Math.ceil(book/pc('bk')),budget=qphones*v('cpp')/1000;
const o={budget:nf(Math.round(budget)),cac:money(acases?budget*1e6/acases:NaN),qphones:nf(qphones),book:nf(book)};for(const k in o)gn.querySelector('[data-g-o='+k+']').textContent=o[k]};
['rev','bill','cpp'].forEach(k=>gq(k).value=fk(k).value);
gn.addEventListener('input',e=>{const k=e.target.dataset.g;if(!k)return;fk(k).value=e.target.value;c.querySelector('[name=mode][value=back]').checked=true;c.querySelector('[name=basis][value=cpp]').checked=true;run();gupd()});
c.addEventListener('input',e=>{const k=e.target.dataset.k;if(k&&gq(k))gq(k).value=e.target.value;gupd()});c.addEventListener('change',gupd);gupd();
let gt;gn.addEventListener('change',()=>{clearTimeout(gt);gt=setTimeout(()=>track('calculator_use',{tool:'quick',place:'funnel'}),400)})}
let t;c.addEventListener('change',()=>{clearTimeout(t);t=setTimeout(()=>track('calculator_use',{tool:'funnel',mode:c.querySelector('[name=mode]:checked').value}),400)})}
/* Trần chi phí: trần 1 khách tiềm năng = giá trị 1 khách × tỷ lệ chốt ÷ ROAS */
const tc=$('ceil');if(tc){const en=document.documentElement.lang==='en';const nf=(v,d=0)=>v.toLocaleString(en?'en-US':'vi-VN',{maximumFractionDigits:d,minimumFractionDigits:d});
const money=vnd=>{if(!isFinite(vnd)||vnd<=0)return '–';return vnd<1e6?(en?'VND '+nf(Math.round(vnd/1e3))+'k':nf(Math.round(vnd/1e3))+' ngàn'):(en?'VND '+nf(vnd/1e6,vnd<1e7?1:0)+'M':nf(vnd/1e6,vnd<1e7?1:0)+' triệu')};
const num=el=>{const v=parseFloat(el&&el.value);return isFinite(v)&&v>0?v:0};const K=k=>tc.querySelector('[data-k='+k+']');const T=k=>tc.querySelector('[data-t='+k+']');
const body=tc.querySelector('tbody'),add=T('add'),MAX=6;const mk=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
const goal=()=>{const mode=tc.querySelector('[name=tmode]:checked').value;tc.querySelectorAll('[data-show]').forEach(e=>e.hidden=e.dataset.show!==mode);
if(mode==='roas'){const r=num(K('roas'));return {roas:r,share:r?1/r:0,ok:r>0}}
const gm=Math.min(num(K('gm')),100)/100,np=Math.min(num(K('np')),100)/100,s=gm-np;return {roas:s>0?1/s:0,share:s>0?s:0,ok:s>0,gm,np}};
const rows=()=>[...body.rows].map(tr=>{const f=k=>tr.querySelector('[data-f='+k+']');return {name:f('name').value.trim()||(en?'Service':'Dịch vụ'),val:num(f('val'))*1e6,rate:Math.min(num(f('rate')),100)/100,cur:num(f('cur'))*1e3}});
const run=()=>{const g=goal(),gl=T('goal');gl.className='cgoal'+(g.ok?'':' bad');gl.replaceChildren();
if(!g.ok){gl.textContent=en?'Your margin leaves nothing for ads at that profit level. Lower the profit to keep, or raise the margin.':'Biên lợi nhuận không còn chỗ cho quảng cáo ở mức lãi này. Giảm lợi nhuận muốn giữ hoặc tăng biên lợi nhuận.'}
else{gl.append(en?'ROAS needed ':'ROAS cần đạt ',mk('b','',nf(g.roas,1)),en?' · ads at most ':' · quảng cáo tối đa ',mk('b','',nf(g.share*100,g.share<.1?1:0)+'%'),en?' of revenue':' doanh thu')}
const rs=rows().map(r=>{const ceil=g.ok?r.val*r.rate/g.roas:0,cust=g.ok?r.val/g.roas:0;return Object.assign(r,{ceil,cust})});
const mx=Math.max(1,...rs.map(r=>Math.max(r.ceil,r.cur)));const bars=T('bars'),chk=T('chk');bars.replaceChildren();chk.replaceChildren();
rs.forEach(r=>{const cb=mk('div','cb'),h=mk('div','cb-h');h.append(mk('span','',r.name),mk('b','',money(r.ceil)));const t=mk('div','cb-t'),i=mk('i');i.style.width=(100*r.ceil/mx)+'%';t.append(i);
if(r.cur){const u=mk('u');u.style.left=Math.min(100,100*r.cur/mx)+'%';t.append(u)}
cb.append(h,t,mk('p','cb-s',(en?'Per customer at most ':'Tối đa cho 1 khách chốt: ')+money(r.cust)));bars.append(cb);
const d=mk('div');const nm=mk('b','',r.name);
if(!r.ceil){d.className='na';d.append(nm,!g.ok?(en?'Set a goal that leaves room for ads first.':'Đặt mục tiêu còn chỗ cho quảng cáo trước.'):!r.val?(en?'Enter the value per customer.':'Nhập giá trị 1 khách.'):(en?'Enter a close rate above 0 to get a ceiling.':'Nhập tỷ lệ chốt lớn hơn 0 để có trần.'))}
else if(!r.cur){d.className='na';d.append(nm,en?'Enter what you pay per lead to compare.':'Nhập chi phí đang trả cho 1 khách tiềm năng để so.')}
else{const over=r.cur>r.ceil,need=r.cur*g.roas/r.val,act=r.val*r.rate/r.cur;d.className=over?'ov':'ok';
const pct=over?(r.cur/r.ceil-1)*100:(1-r.cur/r.ceil)*100;
d.append(nm,mk('em','',over?(en?'Over the ceiling by ':'Vượt trần ')+nf(pct,pct<10?1:0)+'%':(en?'Within the ceiling, ':'Trong trần, còn dư ')+nf(pct,pct<10?1:0)+'%'),
(en?'. Estimated ROAS now: ':'. ROAS ước tính hiện tại: ')+nf(act,1)+(en?'. To keep this cost you need a close rate of at least ':'. Muốn giữ mức chi phí này cần chốt tối thiểu ')+(need>1?(en?'over 100%, so the cost must come down':'trên 100%, tức phải giảm chi phí'):nf(need*100,need<.1?1:0)+'%')+'.')}
chk.append(d)});
add.hidden=body.rows.length>=MAX;body.querySelectorAll('.x').forEach(b=>b.hidden=body.rows.length<=1);if(window._tcGon)window._tcGon(g,rs[0])};
add.addEventListener('click',()=>{if(body.rows.length>=MAX)return;const tr=body.rows[body.rows.length-1].cloneNode(true);tr.querySelectorAll('input').forEach(i=>{i.value=i.dataset.f==='name'?(en?'Service ':'Dịch vụ ')+(body.rows.length+1):i.dataset.f==='cur'?'':i.value});body.append(tr);run();tr.querySelector('input').focus()});
body.addEventListener('click',e=>{const b=e.target.closest('.x');if(!b||body.rows.length<=1)return;b.closest('tr').remove();run()});
tc.addEventListener('input',run);tc.addEventListener('change',run);
const gn=$('tc-gon');if(gn){const G=k=>gn.querySelector('[data-g='+k+']'),F=k=>body.rows[0].querySelector('[data-f='+k+']');
G('val').value=F('val').value;G('rate').value=F('rate').value;G('roas').value=K('roas').value;
window._tcGon=(g,r)=>{const o={lead:money(r.ceil),cust:money(r.cust),share:g.ok?nf(g.share*100,g.share<.1?1:0)+'%':'–',per100:money(r.ceil*100)};for(const k in o)gn.querySelector('[data-t-o='+k+']').textContent=o[k];
if(document.activeElement&&gn.contains(document.activeElement))return;G('val').value=F('val').value;G('rate').value=F('rate').value;if(tc.querySelector('[name=tmode]:checked').value==='roas')G('roas').value=K('roas').value};
gn.addEventListener('input',e=>{const k=e.target.dataset.g;if(!k)return;if(k==='roas'){tc.querySelector('[name=tmode][value=roas]').checked=true;K('roas').value=e.target.value}else F(k).value=e.target.value;run()});
let gt;gn.addEventListener('change',()=>{clearTimeout(gt);gt=setTimeout(()=>track('calculator_use',{tool:'ceiling_quick'}),400)})}
run();let t2;tc.addEventListener('change',()=>{clearTimeout(t2);t2=setTimeout(()=>track('calculator_use',{tool:'ceiling',mode:tc.querySelector('[name=tmode]:checked').value}),400)})}
})();
</script>
