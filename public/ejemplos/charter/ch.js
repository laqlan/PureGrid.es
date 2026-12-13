(function(){
var root=document.documentElement,KEY='pg-ch-tipo',blocks=[].slice.call(document.querySelectorAll('.cx'));
function show(k){if(!blocks.some(function(b){return b.dataset.c===k}))k=blocks[0].dataset.c;blocks.forEach(function(b){b.hidden=b.dataset.c!==k});root.dataset.c=k;try{localStorage.setItem(KEY,k)}catch(_){}
document.querySelectorAll('.tsw-p button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.k===k?'true':'false')});var cx=blocks.filter(function(b){return b.dataset.c===k})[0];if(cx&&cx._sea)cx._sea()}
var sw=document.getElementById('tsw'),btn=sw.querySelector('.tsw-btn');
btn.addEventListener('click',function(){var o=sw.classList.toggle('open');btn.setAttribute('aria-expanded',o)});
sw.querySelectorAll('.tsw-p button').forEach(function(b){b.addEventListener('click',function(){show(b.dataset.k);window.scrollTo({top:0})})});
document.addEventListener('click',function(ev){if(!sw.contains(ev.target)){sw.classList.remove('open');btn.setAttribute('aria-expanded','false')}});
function eur(v){return Math.round(v).toLocaleString('es-ES')+' €'}
function hash(s){var h=0;for(var i=0;i<s.length;i++)h=(h*31+s.charCodeAt(i))|0;return Math.abs(h)}
var MN=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'];
var DIRS=['N','NE','E','SE','S','SO','O','NO'];
blocks.forEach(function(cx){
 var cfg=JSON.parse(cx.dataset.cfg),k=cx.dataset.c,opt=0,date=null;
 // ---- map
 var svg=cx.querySelector('.map'),route=svg.querySelector('.route'),boat=svg.querySelector('.boat'),info=cx.querySelector('.minfo');
 function drawRoute(i){var r=cfg.opts[i].r,pts=r.map(function(s){return cfg.stops[s]}),d='';
  pts.forEach(function(p,j){if(!j){d='M'+p[1]+' '+p[2];return}var q=pts[j-1],mx=(q[1]+p[1])/2+(p[2]-q[2])*.25+18,my=(q[2]+p[2])/2-(p[1]-q[1])*.25-6;d+=' Q'+mx+' '+my+' '+p[1]+' '+p[2]});
  route.setAttribute('d',d);var port=cfg.stops[r[0]];boat.setAttribute('transform','translate('+port[1]+' '+port[2]+')');
  svg.querySelectorAll('.st').forEach(function(g){var on=r.indexOf(g.dataset.s)>-1;g.classList.toggle('on',on);g.classList.toggle('dim',!on)});
  var uniq=[];r.forEach(function(s){if(uniq.indexOf(s)<0)uniq.push(s)});
  info.querySelector('.mi-n').textContent=cfg.opts[i].n;info.querySelector('.mi-d').textContent=cfg.opts[i].d+' · salida desde '+cfg.stops[r[0]][0];
  info.querySelector('.mi-r').innerHTML=uniq.map(function(s){return '<li>'+cfg.stops[s][0]+'</li>'}).join('');
  cx.querySelectorAll('.rt').forEach(function(b){b.classList.toggle('on',+b.dataset.i===i)})}
 cx.querySelectorAll('.rt').forEach(function(b){b.addEventListener('click',function(){drawRoute(+b.dataset.i)})});
 svg.querySelectorAll('.st').forEach(function(g){function f(){var s=cfg.stops[g.dataset.s];info.querySelector('.mi-n').textContent=s[0];info.querySelector('.mi-d').textContent=s[3]}
  g.addEventListener('click',f);g.addEventListener('keydown',function(ev){if(ev.key==='Enter')f()})});
 drawRoute(0);
 // ---- sea conditions
 var thr=cfg.thr,loaded=false;
 function paint(w,g,dir,wave,src){cx.querySelector('.w-wind').textContent=Math.round(w)+' nudos';cx.querySelector('.w-gust').textContent=Math.round(g)+' nudos';
  cx.querySelector('.w-dir').textContent=DIRS[Math.round(dir/45)%8];cx.querySelector('.w-wave').textContent=wave==null?'–':wave.toFixed(1)+' m';
  var lvl=(w<=thr[0]&&(wave==null||wave<=thr[1]))?'g':(w<=thr[2]&&(wave==null||wave<=thr[3]))?'a':'r',L=cx.querySelector('.light');L.className='light '+lvl;
  L.querySelector('.lt-t').textContent={g:'Buen día para salir',a:'Salimos con precaución',r:'Hoy no salimos'}[lvl];
  L.querySelector('.lt-s').textContent={g:'Mar en calma, ideal para nadar y hacer snorkel.',a:'Puede haber algo de movimiento: elegimos las calas más protegidas.',r:'Te cambiamos la fecha gratis o te devolvemos el importe.'}[lvl];
  cx.querySelector('.src').textContent=src}
 function sea(){if(loaded)return;loaded=true;var ctl=('AbortController' in window)?new AbortController():null;var to=setTimeout(function(){if(ctl)ctl.abort()},6000);
  var q='latitude='+cfg.lat+'&longitude='+cfg.lon;
  Promise.all([fetch('https://api.open-meteo.com/v1/forecast?'+q+'&current=wind_speed_10m,wind_gusts_10m,wind_direction_10m&wind_speed_unit=kn',{signal:ctl&&ctl.signal}).then(function(r){return r.json()}),
   fetch('https://marine-api.open-meteo.com/v1/marine?'+q+'&current=wave_height',{signal:ctl&&ctl.signal}).then(function(r){return r.json()}).catch(function(){return null})])
  .then(function(a){clearTimeout(to);var c=a[0].current,wv=a[1]&&a[1].current?a[1].current.wave_height:null;paint(c.wind_speed_10m,c.wind_gusts_10m,c.wind_direction_10m,wv,'Datos en tiempo real de Open-Meteo · '+new Date().toLocaleTimeString('es-ES',{hour:'2-digit',minute:'2-digit'}))})
  .catch(function(){paint(9,13,90,0.4,'Datos de ejemplo (no se pudo conectar con el servicio meteorológico).')})}
 cx._sea=sea;if(!cx.hidden)sea();
 // ---- calendar & price
 var today=new Date();today.setHours(0,0,0,0);var view=new Date(today.getFullYear(),today.getMonth(),1);
 for(var g=0;g<12&&cfg.season.indexOf(view.getMonth()+1)<0;g++)view.setMonth(view.getMonth()+1);
 var minView=new Date(today.getFullYear(),today.getMonth(),1),grid=cx.querySelector('.cal-g');
 function avail(d){if(d<today)return 'past';if(cfg.season.indexOf(d.getMonth()+1)<0)return 'off';var h=hash(k+opt+d.toDateString())%10;return h<2?'full':h<4?'few':'ok'}
 function cal(){cx.querySelector('.cal-m').textContent=MN[view.getMonth()]+' '+view.getFullYear();cx.querySelector('.prev').disabled=view<=minView;
  grid.innerHTML=['L','M','X','J','V','S','D'].map(function(x){return '<span class="dn">'+x+'</span>'}).join('');
  var first=(view.getDay()+6)%7;for(var i=0;i<first;i++)grid.appendChild(document.createElement('span'));
  var days=new Date(view.getFullYear(),view.getMonth()+1,0).getDate();
  for(var dd=1;dd<=days;dd++){var d=new Date(view.getFullYear(),view.getMonth(),dd),a=avail(d),b=document.createElement('button');b.type='button';b.textContent=dd;
   b.className='cd'+(a==='ok'?'':' '+a)+(cfg.high.indexOf(d.getMonth()+1)>-1&&a!=='off'&&a!=='past'?' hi':'')+(date&&d.getTime()===date.getTime()?' on':'');
   b.disabled=a==='full'||a==='off'||a==='past';b.title={ok:'Libre',few:'Últimas plazas',full:'Completo',off:'Fuera de temporada',past:''}[a];
   (function(d){b.addEventListener('click',function(){date=d;cal();price()})})(d);grid.appendChild(b)}}
 cx.querySelector('.prev').addEventListener('click',function(){view.setMonth(view.getMonth()-1);cal()});
 cx.querySelector('.next').addEventListener('click',function(){view.setMonth(view.getMonth()+1);cal()});
 var ppl=cx.querySelector('.ppl'),qty=cx.querySelector('.qty'),qw=cx.querySelector('.qtyw'),go=cx.querySelector('.go');
 function price(){var o=cfg.opts[opt],n=+ppl.value,base=o.p,lines=[];qw.hidden=o.unit!=='moto';
  if(cfg.per==='persona')base=o.unit==='moto'?o.p*(+qty.value):o.p*n;
  var hi=date&&cfg.high.indexOf(date.getMonth()+1)>-1,sup=hi?Math.round(base*.15):0;
  lines.push([o.n+(cfg.per==='persona'&&o.unit!=='moto'?' × '+n:o.unit==='moto'?' × '+qty.value+' moto(s)':''),eur(base)]);if(hi)lines.push(['Temporada alta (+15 %)',eur(sup)]);
  var ex=0;cx.querySelectorAll('.ex input:checked').forEach(function(c){var p=+c.dataset.p,v=c.dataset.u==='pers'?p*n:p;ex+=v;lines.push([c.parentNode.querySelector('span').textContent,eur(v)])});
  var tot=base+sup+ex;cx.querySelector('.sl').innerHTML='<div><dt>Fecha</dt><dd>'+(date?date.toLocaleDateString('es-ES',{weekday:'short',day:'numeric',month:'long'}):'Elige en el calendario')+'</dd></div><div><dt>Personas</dt><dd>'+n+'</dd></div>'+lines.map(function(l){return '<div><dt>'+l[0]+'</dt><dd>'+l[1]+'</dd></div>'}).join('');
  cx.querySelector('.tot b').textContent=eur(tot);cx.querySelector('.dep').textContent='Señal para reservar (30 %): '+eur(tot*.3)+' · Resto el día de la salida';
  go.disabled=!date;go.textContent=date?'Reservar y pagar señal':'Elige una fecha';go._t=tot}
 cx.querySelectorAll('.opt input').forEach(function(r){r.addEventListener('change',function(){opt=+r.value;date=null;cal();price();drawRoute(opt)})});
 [ppl,qty].forEach(function(s){s.addEventListener('change',price)});cx.querySelectorAll('.ex input').forEach(function(c){c.addEventListener('change',price)});
 go.addEventListener('click',function(){var nm=cx.querySelector('.nm-i'),tel=cx.querySelector('.tel-i'),good=true;[nm,tel].forEach(function(i){var bad=!i.value.trim();i.classList.toggle('err',bad);if(bad)good=false});if(!good)return;
  var ok=cx.querySelector('.sum .ok');ok.querySelector('.okt').textContent=cfg.opts[opt].n+' · '+date.toLocaleDateString('es-ES',{weekday:'long',day:'numeric',month:'long'})+' · '+ppl.value+' pers. · '+eur(go._t);
  [].forEach.call(ok.parentNode.children,function(ch){if(ch!==ok&&ch.tagName!=='H3')ch.hidden=true});ok.hidden=false});
 cal();price();
});
var start=null;try{start=new URLSearchParams(location.search).get('tipo')||localStorage.getItem(KEY)}catch(_){}show(start||blocks[0].dataset.c);
})();