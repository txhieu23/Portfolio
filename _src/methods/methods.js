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
/* Tab "Cách tôi làm" (không có JavaScript thì hiện cả 3 phần) */
const tabs=[...document.querySelectorAll('[role=tab]')];
const show=t=>{tabs.forEach(x=>{const on=x===t;x.setAttribute('aria-selected',String(on));x.tabIndex=on?0:-1;$(x.getAttribute('aria-controls')).hidden=!on})};
tabs.forEach((t,i)=>{t.addEventListener('click',()=>{show(t);track('tab_view',{tab:t.id})});t.addEventListener('keydown',e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){const n=tabs[(i+(e.key==='ArrowRight'?1:tabs.length-1))%tabs.length];show(n);n.focus()}})});
if(tabs.length){document.documentElement.classList.add('js');show(tabs[0])}
/* Tính thử nhanh trên trang Phương pháp: cùng công thức với bản đầy đủ, dùng tỷ lệ mẫu */
const mc=$('tinh-nhanh');if(mc){const en=document.documentElement.lang==='en',nf=(v,d=0)=>v.toLocaleString(en?'en-US':'vi-VN',{maximumFractionDigits:d,minimumFractionDigits:d});
const full=mc.querySelector('.mc-full'),base=full.getAttribute('href').split('#')[0];
const mrun=()=>{const g=k=>Math.max(0,parseFloat(mc.querySelector('[data-q='+k+']').value)||0);const rev=g('rev'),bill=Math.max(g('bill'),.01),cpp=g('cpp');
const cases=Math.ceil(rev/bill),acases=Math.ceil(cases*.7),checkin=Math.ceil(acases/.7),book=Math.ceil(checkin/.6),qphones=Math.ceil(book/.25),budget=qphones*cpp/1000,cac=acases?budget*1e6/acases:0;
const o={budget:nf(Math.round(budget)),cac:cac<=0?'–':cac<1e6?(en?'VND '+nf(Math.round(cac/1e3))+'k':nf(Math.round(cac/1e3))+' ngàn'):(en?'VND '+nf(cac/1e6,1)+'M':nf(cac/1e6,1)+' triệu'),qphones:nf(qphones),book:nf(book)};
for(const k in o)mc.querySelector('[data-q-o='+k+']').textContent=o[k];
full.href=base+'?rev='+rev+'&bill='+g('bill')+'&cpp='+cpp+'#day-du'};
mc.addEventListener('input',mrun);mrun();let mt;mc.addEventListener('change',()=>{clearTimeout(mt);mt=setTimeout(()=>track('calculator_use',{tool:'quick',place:'hub'}),400)})}
/* Nhịp chăm sóc: đặt chấm theo thang log ngày (dùng cho cả trang chính và pop-up) */
const pos=d=>Math.log(1+Math.max(0,d))/Math.log(366)*100;
const placeCad=r=>r.querySelectorAll('.cad [data-d]').forEach(el=>{el.style.left=(3+pos(parseFloat(el.dataset.d))*0.92)+'%'});
placeCad(document);
/* Pop-up cho mục nhỏ */
const dlg=$('pop');if(dlg){const box=dlg.querySelector('.pop-c');
document.addEventListener('click',e=>{const a=e.target.closest('a.pop');if(!a||!dlg.showModal)return;const t=document.getElementById(a.dataset.tpl);if(!t)return;e.preventDefault();box.replaceChildren(t.content.cloneNode(true));placeCad(box);dlg.showModal();dlg.scrollTop=0;track('popup_open',{item:a.dataset.tpl,page:pg})});
dlg.querySelector('.pop-x').addEventListener('click',()=>dlg.close());dlg.addEventListener('click',e=>{if(e.target===dlg)dlg.close()})}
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
P('costl').textContent=(en?'Cost per ':'Chi phí 1 ')+NAME[b].replace(/s$/,'');
const fd=c.querySelector('[data-diag-txt]');
if(fd){const stp=[['qm',en?'Message → Quality message':'Tin nhắn → Tin chất lượng',r.qm],['m2p',en?'Quality message → Number':'Tin chất lượng → Số',r.m2p],['qp',en?'Number → Quality number':'Số → Số chất lượng',r.qp],['bk',en?'Quality number → Booking':'Số chất lượng → Booking',r.bk],['show',en?'Booking → Check-in':'Booking → Đến cửa',r.show],['close',en?'Check-in → Case':'Đến cửa → Chốt ca',r.close]].sort((x,y)=>x[2]-y[2])[0];
fd.replaceChildren();fd.append(en?'Biggest cost jump: ':'Điểm làm chi phí tăng mạnh nhất: ',Object.assign(document.createElement('b'),{textContent:stp[1]+' ('+nf(stp[2]*100)+'%)'}),en?'. Fixing this stage before adding ad budget lowers your cost per case. ':'. Sửa tầng này trước khi tăng ngân sách sẽ giảm rõ chi phí mỗi ca. ',roas>0&&roas<3?(en?'Ad ROAS is thin ('+nf(roas,1)+').':'ROAS quảng cáo đang mỏng ('+nf(roas,1)+').'):'')}};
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

/* Ba công cụ: hòa vốn, tầng rơi khách, câu hỏi trước thủ thuật */
{const en=document.documentElement.lang==='en';const nf=(v,d=0)=>v.toLocaleString(en?'en-US':'vi-VN',{maximumFractionDigits:d,minimumFractionDigits:d});
const money=vnd=>{if(!isFinite(vnd))return '–';const a=Math.abs(vnd),s=vnd<0?'−':'';if(a<1e6)return s+(en?'VND '+nf(Math.round(a/1e3))+'k':nf(Math.round(a/1e3))+' ngàn');const d=a<1e7?1:0;return s+(en?'VND '+nf(a/1e6,d)+'M':nf(a/1e6,d)+' triệu')};
const n0=el=>{const v=parseFloat(el&&el.value);return isFinite(v)&&v>0?v:0};const mk=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
const pct=(v,d)=>nf(v*100,d==null?(v<.1?1:0):d)+'%';
const be=$('be');if(be){const K=k=>be.querySelector('[data-k='+k+']'),V=k=>n0(K(k)),O=k=>be.querySelector('[data-o='+k+']');
const run=()=>{const P=V('price')*1e3,G=V('cogs')*1e3,S=V('ship')*1e3,f=Math.min(V('fee'),100)/100,r=Math.min(V('ret'),100)/100,m=Math.min(V('margin'),100)/100,sp=V('spend')*1e6,ord=V('orders'),fx=V('fixed')*1e6;
const d=1-r,rev=d*P,fee=rev*f,cg=d*G,C=rev-fee-cg-S,tc=C-m*rev;
const o={becpa:C>0?money(C):'–',beroas:C>0?nf(P/C,1):'–',tcpa:tc>0?money(tc):'–',troas:tc>0?nf(P/tc,1):'–'};for(const k in o)O(k).textContent=o[k];
const wf=be.querySelector('[data-t=wf]');wf.replaceChildren();const sc=P||1;
[[en?'Order price':'Giá bán 1 đơn',P,'in'],[en?'Lost to returns and cancels':'Mất do hoàn, hủy',-(P-rev),'out'],[en?'Platform and payment fees':'Phí sàn, thanh toán',-fee,'out'],[en?'Product cost (delivered orders)':'Giá vốn (đơn giao thành công)',-cg,'out'],[en?'Packing and shipping':'Đóng gói, ship',-S,'out'],[en?'Left for ads and profit':'Còn lại cho quảng cáo và lãi',C,'res'+(C<=0?' neg':'')]]
.forEach(([l,v,c])=>{const w=mk('div','w '+c);w.append(mk('span','',l),mk('b','',money(v)));const i=mk('i'),u=mk('u');u.style.left='0';u.style.width=Math.min(100,100*Math.abs(v)/sc)+'%';i.append(u);w.append(i);wf.append(w)});
const ru=be.querySelector('[data-t=run]');ru.replaceChildren();const box=mk('div');
if(C<=0){box.className='ov';box.append(mk('b','',en?'Each order loses money before any ads':'Mỗi đơn đã lỗ trước khi chạy quảng cáo'),en?'Raise the price, cut product or shipping cost, or lower returns first.':'Tăng giá, giảm giá vốn hoặc ship, hoặc giảm đơn hoàn trước đã.')}
else if(!sp||!ord){box.className='na';box.append(mk('b','',en?'No ad numbers yet':'Chưa có số quảng cáo'),en?'Enter last month\'s ad spend and orders to check.':'Nhập chi quảng cáo và số đơn tháng gần nhất để kiểm.')}
else{const cpa=sp/ord,roas=ord*P/sp,pf=ord*(C-cpa),net=pf-fx,ok=cpa<=C;box.className=ok?'ok':'ov';
box.append(mk('b','',(en?'Ad cost per order now: ':'Chi quảng cáo 1 đơn hiện tại: ')+money(cpa)+' · ROAS '+nf(roas,1)),
mk('em','',ok?(cpa<=tc?(en?'Profitable and within your profit target. ':'Có lãi và đạt mức lãi muốn giữ. '):(en?'Profitable, but below your profit target. ':'Có lãi nhưng chưa đạt mức lãi muốn giữ. ')):(en?'Losing money on every order from ads. ':'Đang lỗ trên mỗi đơn từ quảng cáo. ')),
(en?'Profit from ads this month: ':'Lãi từ quảng cáo trong tháng: ')+money(pf)+'.');
if(fx){const p2=mk('p','',(en?'After fixed costs: ':'Sau chi phí cố định: ')+money(net)+'. ');p2.style.margin='6px 0 0';if(C-cpa>0)p2.append((en?'Orders needed each month to cover fixed costs at this ad cost: ':'Số đơn cần mỗi tháng để gánh chi phí cố định ở mức chi này: ')+nf(Math.ceil(fx/(C-cpa)))+'.');box.append(p2)}}
ru.append(box)};
be.addEventListener('input',run);run();
const gn=$('be-gon');if(gn){const G=k=>gn.querySelector('[data-g='+k+']');const sync=()=>{gn.querySelectorAll('[data-g-o]').forEach(e=>e.textContent=O(e.dataset.gO).textContent);gn.querySelectorAll('[data-g]').forEach(i=>{if(document.activeElement!==i)i.value=K(i.dataset.g).value})};
gn.addEventListener('input',e=>{const k=e.target.dataset.g;if(!k)return;K(k).value=e.target.value;run();sync()});be.addEventListener('input',sync);sync();
let gt;gn.addEventListener('change',()=>{clearTimeout(gt);gt=setTimeout(()=>track('calculator_use',{tool:'breakeven_quick'}),400)})}
let t3;be.addEventListener('change',()=>{clearTimeout(t3);t3=setTimeout(()=>track('calculator_use',{tool:'breakeven'}),400)})}
const lk=$('leak');if(lk){const rows=[...lk.querySelectorAll('tbody tr')];const T=k=>lk.querySelector('[data-t='+k+']');
const run=()=>{const st=rows.map(tr=>({name:tr.querySelector('.sn').textContent,n:n0(tr.querySelector('[data-f=n]')),t:Math.min(n0(tr.querySelector('[data-f=t]')),100)/100,r:tr.querySelector('[data-r]')}));
const last=st[st.length-1].n,val=n0(lk.querySelector('[data-k=val]'))*1e6;let warn=false;
st.forEach((s,i)=>{if(!i){s.r.textContent='';return}const p=st[i-1].n;s.a=p?s.n/p:0;if(s.n>p)warn=true;s.r.textContent=p?pct(s.a):'–';
s.gain=(s.a>0&&s.t>s.a)?last*(s.t/s.a-1):0});
const steps=st.slice(1).map((s,i)=>Object.assign(s,{i:i+1,from:st[i].name})).sort((a,b)=>b.gain-a.gain);const top=steps[0]&&steps[0].gain>0?steps[0]:null;
const bars=T('bars');bars.replaceChildren();const n1=st[0].n||1;st.forEach((s,i)=>{const e=mk('div','s'+(top&&top.i===i?' hot':''));e.append(mk('span','',s.name),mk('b','',nf(s.n)));const b=mk('i');b.style.width=Math.min(100,100*s.n/n1)+'%';e.append(b);bars.append(e)});
const rk=T('rank');rk.replaceChildren();steps.forEach((s,j)=>{const e=mk('div',s.gain>0?(j===0?'top':''):'z');e.append(mk('strong','',s.from+' → '+s.name),mk('span','',(en?'Now ':'Hiện ')+(s.a?pct(s.a):'–')+(en?', compare ':', so sánh ')+(s.t?pct(s.t):'–')),mk('b','',s.gain>0?'+'+nf(s.gain,s.gain<10?1:0)+(en?' cases':' ca'):'0'));rk.append(e)});
const v=T('verdict');v.replaceChildren();lk.querySelectorAll('.lq').forEach(q=>q.hidden=!top||+q.dataset.step!==top.i);
if(warn){v.append(mk('strong','',en?'Check your counts':'Kiểm lại cách đếm'),en?'A later stage has more people than the stage above it. Count every stage over the same month and the same source.':'Có tầng sau nhiều người hơn tầng trước. Hãy đếm mọi tầng trong cùng một tháng, cùng một nguồn.')}
else if(!top){v.append(mk('strong','',en?'Every stage meets its comparison rate':'Mọi tầng đã bằng hoặc vượt mức so sánh'),en?'Raise a comparison rate to find the next thing to fix.':'Nâng mức so sánh lên để tìm chỗ cần sửa tiếp theo.')}
else{v.append(mk('strong','',(en?'Fix first: ':'Sửa trước: ')+top.from+' → '+top.name),(en?'Bringing this stage from ':'Đưa tầng này từ ')+pct(top.a)+(en?' to ':' lên ')+pct(top.t)+(en?' adds about ':' thêm khoảng ')+nf(top.gain,top.gain<10?1:0)+(en?' cases a month':' ca mỗi tháng')+(val?(en?', around ':', tương đương ')+money(top.gain*val)+(en?' in revenue.':' doanh thu.'):'.'))}};
lk.addEventListener('input',run);run();let t4;lk.addEventListener('change',()=>{clearTimeout(t4);t4=setTimeout(()=>track('calculator_use',{tool:'leak'}),400)})}
const ak=$('ask');if(ak){const fam=ak.querySelector('[data-fam]'),deep=ak.querySelector('[data-deep]'),cnt=ak.querySelector('[data-t=count]');
const vis=()=>[...ak.querySelectorAll('.ag')].filter(g=>!g.hidden);
const run=()=>{const t=ak.querySelector('[name=atype]:checked').value,f=fam.checked,dp=deep.checked;let n=0,d=0;
ak.querySelectorAll('.ag').forEach(g=>{let k=0;g.querySelectorAll('li').forEach(li=>{const w=li.dataset.for;const on=(w==='all'||w===t||(w==='family'&&f))&&(dp||!li.hasAttribute('data-deep'));li.hidden=!on;if(on){k++;if(li.querySelector('input').checked)d++}});g.hidden=!k;n+=k});
cnt.textContent=en?n+' questions, '+d+' asked':n+' câu hỏi, đã hỏi '+d};
ak.addEventListener('change',run);run();
ak.querySelector('[data-t=print]').addEventListener('click',()=>{track('calculator_use',{tool:'askdoc_print'});window.print()});
const cp=ak.querySelector('[data-t=copy]'),cpl=cp.textContent;cp.addEventListener('click',async()=>{const tx=vis().map(g=>g.querySelector('h3').textContent+'\n'+[...g.querySelectorAll('li:not([hidden])>label>span')].map(s=>'- '+s.textContent).join('\n')).join('\n\n');
try{await navigator.clipboard.writeText(document.querySelector('h1').textContent+'\n\n'+tx);cp.textContent=en?'Copied':'Đã sao chép'}catch(e){cp.textContent=en?'Copy failed, use Print':'Không sao chép được, hãy dùng In ra'}track('calculator_use',{tool:'askdoc_copy'});setTimeout(()=>cp.textContent=cpl,2000)});
/* Gửi cho người thân: link chỉ mang loại thủ thuật và hai ô tích, không mang dấu "đã hỏi"; điện thoại mở bảng chia sẻ, máy tính sao chép link */
const sh=ak.querySelector('[data-t=share]'),shs=sh.querySelector('span'),shl=shs.textContent;let sht;
const shMsg=m=>{shs.textContent=m;clearTimeout(sht);sht=setTimeout(()=>shs.textContent=shl,2600)};
sh.addEventListener('click',async()=>{const t=ak.querySelector('[name=atype]:checked').value,u=new URLSearchParams({atype:t});
if(fam.checked)u.set('fam','1');if(deep.checked)u.set('deep','1');u.set('utm_source','chia-se');u.set('utm_medium','share');u.set('utm_campaign','askdoc');
const url=location.origin+location.pathname+'?'+u,p={tool:'askdoc_share',atype:t,fam:fam.checked?1:0,deep:deep.checked?1:0,lang:document.documentElement.lang};
if(navigator.share&&matchMedia('(pointer:coarse)').matches){try{await navigator.share({title:document.querySelector('h1').textContent,text:en?'Questions worth asking before the procedure:':'Mấy câu nên hỏi trước khi làm thủ thuật:',url});track('calculator_use',Object.assign({method:'native'},p));return}catch(e){if(e.name==='AbortError'){track('share_cancel',p);return}}}
try{await navigator.clipboard.writeText(url);shMsg(en?'Link copied':'Đã sao chép link');track('calculator_use',Object.assign({method:'copy_link'},p))}catch(e){shMsg(en?'Could not copy the link':'Không sao chép được link')}})}}
/* Lưu số đã nhập lên link: mở lại hoặc gửi link cho người khác vẫn giữ nguyên số */
{const roots=['calc','ceil','be','leak','ask'].map(id=>$(id)).filter(Boolean);
if(roots.length){const clean=s=>String(s).replace(/[|;]/g,' ').slice(0,40);
const rowsOf=r=>[...r.querySelectorAll('tbody tr')].filter(tr=>tr.querySelector('[data-f]'));
const save=()=>{const q=new URLSearchParams();roots.forEach(r=>{
r.querySelectorAll('[data-k]').forEach(i=>{if(i.value!=='')q.set(i.dataset.k,i.value)});
r.querySelectorAll('input[type=radio]:checked').forEach(i=>q.set(i.name,i.value));
const rs=rowsOf(r);if(rs.length)q.set('r',rs.map(tr=>[...tr.querySelectorAll('[data-f]')].map(i=>clean(i.value)).join('|')).join(';'));
const fam=r.querySelector('[data-fam]');if(fam&&fam.checked)q.set('fam','1');
const dp=r.querySelector('[data-deep]');if(dp&&dp.checked)q.set('deep','1');
const cbs=[...r.querySelectorAll('input[type=checkbox]:not([data-fam]):not([data-deep])')];if(cbs.length){const on=cbs.map((b,i)=>b.checked?i:-1).filter(i=>i>=0);if(on.length)q.set('c',on.join('.'))}});
history.replaceState(null,'',location.pathname+(q.toString()?'?'+q:'')+location.hash)};
const q=new URLSearchParams(location.search);
if([...q.keys()].length){roots.forEach(r=>{
r.querySelectorAll('[data-k]').forEach(i=>{const v=q.get(i.dataset.k);if(v!=null&&v!==''&&isFinite(parseFloat(v)))i.value=v});
r.querySelectorAll('input[type=radio]').forEach(i=>{if(q.get(i.name)===i.value)i.checked=true});
if(q.has('r')){const want=q.get('r').split(';').slice(0,6),add=r.querySelector('[data-t=add]');
if(add)while(rowsOf(r).length<want.length&&!add.hidden){const n=rowsOf(r).length;add.click();if(rowsOf(r).length===n)break}
rowsOf(r).forEach((tr,ri)=>{if(!want[ri])return;const vs=want[ri].split('|');tr.querySelectorAll('[data-f]').forEach((i,fi)=>{const v=vs[fi];if(v==null)return;if(i.type==='number'?isFinite(parseFloat(v))||v==='':true)i.value=v})})}
const fam=r.querySelector('[data-fam]');if(fam&&q.has('fam'))fam.checked=true;
const dp=r.querySelector('[data-deep]');if(dp&&q.has('deep'))dp.checked=true;
if(q.has('c')){const cbs=[...r.querySelectorAll('input[type=checkbox]:not([data-fam]):not([data-deep])')];q.get('c').split('.').forEach(i=>{const b=cbs[+i];if(b)b.checked=true})}
r.dispatchEvent(new Event('input',{bubbles:true}));if(r.id==='ask')r.dispatchEvent(new Event('change',{bubbles:true}))})}
let st;const later=()=>{clearTimeout(st);st=setTimeout(save,350)};document.addEventListener('input',later);document.addEventListener('change',later);document.addEventListener('click',e=>{if(e.target.closest('[data-t=add],.x'))later()})}}
})();
</script>
