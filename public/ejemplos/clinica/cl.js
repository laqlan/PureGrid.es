(function(){
var root=document.documentElement,KEY='pg-cl-tipo',blocks=[].slice.call(document.querySelectorAll('.cx'));
function show(k){if(!blocks.some(function(b){return b.dataset.c===k}))k=blocks[0].dataset.c;blocks.forEach(function(b){b.hidden=b.dataset.c!==k});root.dataset.c=k;try{localStorage.setItem(KEY,k)}catch(_){}
document.querySelectorAll('.tsw-p button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.k===k?'true':'false')})}
var start=null;try{start=new URLSearchParams(location.search).get('tipo')||localStorage.getItem(KEY)}catch(_){}show(start||blocks[0].dataset.c);
var sw=document.getElementById('tsw'),btn=sw.querySelector('.tsw-btn');
btn.addEventListener('click',function(){var o=sw.classList.toggle('open');btn.setAttribute('aria-expanded',o)});
sw.querySelectorAll('.tsw-p button').forEach(function(b){b.addEventListener('click',function(){show(b.dataset.k);window.scrollTo({top:0})})});
document.addEventListener('click',function(ev){if(!sw.contains(ev.target)){sw.classList.remove('open');btn.setAttribute('aria-expanded','false')}});
var DN=['dom','lun','mar','mié','jue','vie','sáb'],DL=['domingo','lunes','martes','miércoles','jueves','viernes','sábado'];
function mins(t){var p=t.split(':');return +p[0]*60+ +p[1]}function fmt(v){return String(Math.floor(v/60)).padStart(2,'0')+':'+String(v%60).padStart(2,'0')}
function hash(s){var h=0;for(var i=0;i<s.length;i++)h=(h*31+s.charCodeAt(i))|0;return Math.abs(h)}
blocks.forEach(function(cx){
 var cfg=JSON.parse(cx.dataset.cfg),TR=cfg.tr;
 cx.querySelector('.hrs').textContent=cfg.days.map(function(d){return DN[d]}).join(' · ')+' · '+cfg.open[0]+'–'+cfg.open[1];
 // price filter
 cx.querySelectorAll('.chip').forEach(function(c){c.addEventListener('click',function(){cx.querySelectorAll('.chip').forEach(function(x){x.classList.toggle('on',x===c)});cx.querySelectorAll('.tr').forEach(function(r){r.hidden=c.dataset.cat&&r.dataset.cat!==c.dataset.cat})})});
 // booking
 var f=cx.querySelector('.book'),sel=f.querySelector('[name=t]'),pro='',day=null,slot=null,steps=cx.querySelectorAll('.steps li');
 function step(n){steps.forEach(function(s,i){s.classList.toggle('on',i<=n)})}
 function goBook(i){sel.value=i;renderSlots();step(1);cx.querySelector('[id$=-reserva]').scrollIntoView({behavior:'smooth'})}
 cx.querySelectorAll('.tr .bk').forEach(function(b){b.addEventListener('click',function(){goBook(b.dataset.i)})});
 cx.querySelectorAll('.pro').forEach(function(p){p.addEventListener('click',function(){pro=p.dataset.s;cx.querySelectorAll('.pro').forEach(function(x){x.classList.toggle('on',x===p)});step(1);renderSlots()})});
 var dwrap=f.querySelector('.days'),t=new Date(),list=[];for(var i=0;list.length<10&&i<21;i++){var d=new Date(t);d.setDate(t.getDate()+i);if(cfg.days.indexOf(d.getDay())>-1)list.push(d)}
 list.forEach(function(d,i){var b=document.createElement('button');b.type='button';b.className='day'+(i===0?' on':'');b.innerHTML='<small>'+DN[d.getDay()]+'</small><b>'+d.getDate()+'</b>';b._d=d;
  b.addEventListener('click',function(){day=d;dwrap.querySelectorAll('.day').forEach(function(x){x.classList.toggle('on',x===b)});step(2);renderSlots()});dwrap.appendChild(b)});day=list[0];
 function renderSlots(){var sw=f.querySelector('.slots'),dur=TR[sel.value][2],o=mins(cfg.open[0]),c=mins(cfg.open[1]),now=new Date();sw.innerHTML='';slot=null;
  var today=day.toDateString()===now.toDateString(),nm=now.getHours()*60+now.getMinutes();
  for(var m=o;m+dur<=c;m+=30){var b=document.createElement('button');b.type='button';b.className='slot';b.textContent=fmt(m);
   var taken=hash(day.toDateString()+m+pro+sel.value)%10<3||(today&&m<nm+30);b.disabled=taken;
   (function(m,b){b.addEventListener('click',function(){slot=fmt(m);sw.querySelectorAll('.slot').forEach(function(x){x.classList.toggle('on',x===b)});step(3)})})(m,b);sw.appendChild(b)}}
 sel.addEventListener('change',function(){step(0);renderSlots()});renderSlots();
 f.addEventListener('submit',function(ev){ev.preventDefault();var good=true;['nm','tel'].forEach(function(n){var i=f.querySelector('[name='+n+']'),bad=!i.value.trim();i.classList.toggle('err',bad);if(bad)good=false});
  f.querySelector('.slots').classList.toggle('err',!slot);if(!slot)good=false;if(!good)return;
  var who=pro||cfg.staff[hash(slot+day)%cfg.staff.length];
  var ok=f.querySelector('.ok');ok.querySelector('.okt').textContent=TR[sel.value][0]+' con '+who+' · '+DL[day.getDay()]+' '+day.getDate()+' a las '+slot;
  [].forEach.call(f.children,function(ch){ch.hidden=ch!==ok});ok.hidden=false;steps.forEach(function(s){s.classList.add('on')})});
 f.querySelector('.again').addEventListener('click',function(){[].forEach.call(f.children,function(ch){ch.hidden=ch.classList.contains('ok')});step(0);renderSlots()});
 // quiz
 var ans=[],qs=cx.querySelectorAll('.q'),res=cx.querySelector('.res'),pick=0;
 qs.forEach(function(q,qi){q.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){ans[qi]=JSON.parse(b.dataset.v);q.hidden=true;
  if(qi<qs.length-1){qs[qi+1].hidden=false;return}
  var best=null;TR.forEach(function(t,i){if(t[1]!==ans[0])return;var s=Math.abs(t[2]-ans[1]);if(best===null||s<best.s)best={i:i,s:s}});pick=best.i;var t=TR[pick];
  res.querySelector('.rn').textContent=t[0];res.querySelector('.rm').textContent=t[2]+' min · '+t[3]+' €';res.querySelector('.rt').textContent=ans[2];res.hidden=false})})});
 res.querySelector('.rbk').addEventListener('click',function(){goBook(pick)});
 res.querySelector('.redo').addEventListener('click',function(){ans=[];res.hidden=true;qs.forEach(function(q,i){q.hidden=i>0})});
 // gift
 var g=cx.querySelector('.gf'),amt=50;function code(){return 'PG-'+(1000+hash((g.to.value||'')+(g.from.value||'')+amt)%9000)}
 function upd(){cx.querySelector('.va').textContent=amt+' €';cx.querySelector('.vto').textContent=g.to.value||'…';cx.querySelector('.vfr').textContent=g.from.value||'…';cx.querySelector('.vm').textContent='“'+(g.msg.value||'¡Feliz cumpleaños!')+'”';cx.querySelector('.code').textContent=code()}
 g.to=g.querySelector('[name=to]');g.from=g.querySelector('[name=from]');g.msg=g.querySelector('[name=msg]');
 g.querySelectorAll('.amts button').forEach(function(b){b.addEventListener('click',function(){amt=+b.dataset.a;g.querySelectorAll('.amts button').forEach(function(x){x.classList.toggle('on',x===b)});upd()})});
 [g.to,g.from,g.msg].forEach(function(i){i.addEventListener('input',upd)});upd();
 g.addEventListener('submit',function(ev){ev.preventDefault();g.querySelector('.ok-msg').hidden=false});
});
})();