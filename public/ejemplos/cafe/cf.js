(function(){
var root=document.documentElement,KEY='pg-cf-tipo',blocks=[].slice.call(document.querySelectorAll('.cx'));
function show(k){if(!blocks.some(function(b){return b.dataset.c===k}))k=blocks[0].dataset.c;blocks.forEach(function(b){b.hidden=b.dataset.c!==k});root.dataset.c=k;try{localStorage.setItem(KEY,k)}catch(_){}
document.querySelectorAll('.tsw-p button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.k===k?'true':'false')})}
var start=null;try{start=new URLSearchParams(location.search).get('tipo')||localStorage.getItem(KEY)}catch(_){}show(start||blocks[0].dataset.c);
var sw=document.getElementById('tsw'),btn=sw.querySelector('.tsw-btn');
btn.addEventListener('click',function(){var o=sw.classList.toggle('open');btn.setAttribute('aria-expanded',o)});
sw.querySelectorAll('.tsw-p button').forEach(function(b){b.addEventListener('click',function(){show(b.dataset.k);window.scrollTo({top:0})})});
document.addEventListener('click',function(ev){if(!sw.contains(ev.target)){sw.classList.remove('open');btn.setAttribute('aria-expanded','false')}});
// time in Spain
function now(){var s=new Date().toLocaleString('en-US',{timeZone:'Europe/Madrid'});return new Date(s)}
function mins(t){var p=t.split(':');return +p[0]*60+ +p[1]}
var DN=['domingo','lunes','martes','miércoles','jueves','viernes','sábado'];
function fmt(v){return (v<0?'-':'')+String(Math.floor(v/60)).padStart(2,'0')+':'+String(v%60).padStart(2,'0')}
blocks.forEach(function(cx){
 var H=JSON.parse(cx.dataset.hours);
 function status(){var n=now(),d=n.getDay(),m=n.getHours()*60+n.getMinutes(),h=H[d],txt,open=false;
  if(h&&m>=mins(h[0])&&m<mins(h[1])){open=true;var left=mins(h[1])-m;txt='Abierto ahora · cierra a las '+h[1]+(left<=60?' (en '+left+' min)':'')}
  else{for(var i=0;i<8;i++){var dd=(d+i)%7,hh=H[dd];if(!hh)continue;if(i===0&&m>=mins(hh[0]))continue;txt='Cerrado · abre '+(i===0?'hoy':i===1?'mañana':'el '+DN[dd])+' a las '+hh[0];break}}
  cx.querySelectorAll('.live').forEach(function(el){el.classList.toggle('open',open);el.querySelector('span').textContent=txt});
  cx.querySelectorAll('.hours li').forEach(function(li){li.classList.toggle('today',+li.dataset.d===d)});return {open:open,n:n,d:d,m:m}}
 status();setInterval(status,60000);
 // pickup slots
 var pick=cx.querySelector('.pick');
 function slots(){var s=status(),out=[],h=H[s.d];pick.innerHTML='';
  if(h){var t=Math.max(s.m+15,mins(h[0])+15);t=Math.ceil(t/15)*15;for(;t<=mins(h[1])-15&&out.length<16;t+=15)out.push('Hoy · '+fmt(t))}
  if(!out.length){for(var i=1;i<8;i++){var dd=(s.d+i)%7,hh=H[dd];if(!hh)continue;for(var t2=mins(hh[0])+30;t2<=mins(hh[0])+180;t2+=30)out.push((i===1?'Mañana':DN[dd][0].toUpperCase()+DN[dd].slice(1))+' · '+fmt(t2));break}}
  out.forEach(function(o){var op=document.createElement('option');op.textContent=o;pick.appendChild(op)})}
 slots();
 // cart
 var cart={},lines=cx.querySelector('.lines'),tot=cx.querySelector('.tot b'),send=cx.querySelector('.send');
 function eur(v){return v.toFixed(2).replace('.',',')+' €'}
 function render(){var t=0,html='';Object.keys(cart).forEach(function(n){var c=cart[n];if(!c.q)return;t+=c.q*c.p;html+='<li><span>'+c.q+'× '+n+'</span><span>'+eur(c.q*c.p)+'</span></li>'});
  lines.innerHTML=html||'<li class="empty">Añade algo de la carta.</li>';tot.textContent=eur(t);send.disabled=!t;
  cx.querySelectorAll('.it').forEach(function(it){var c=cart[it.dataset.n],q=c?c.q:0;it.querySelector('.qty b').textContent=q;it.classList.toggle('has',q>0)})}
 cx.querySelectorAll('.it').forEach(function(it){var n=it.dataset.n,p=+it.dataset.p;
  it.querySelector('.inc').addEventListener('click',function(){cart[n]=cart[n]||{q:0,p:p};cart[n].q++;render()});
  it.querySelector('.dec').addEventListener('click',function(){if(cart[n]&&cart[n].q)cart[n].q--;render()})});
 var ok=cx.querySelector('.cart .ok'),who=cx.querySelector('.who');
 send.addEventListener('click',function(){if(!who.value.trim()){who.classList.add('err');who.focus();return}who.classList.remove('err');
  var num=Math.floor(100+Math.random()*900);ok.querySelector('.okt').textContent='Pedido #'+num+' para '+who.value.trim()+' · '+pick.value+' · '+tot.textContent;
  [].forEach.call(ok.parentNode.children,function(ch){if(ch!==ok&&ch.tagName!=='H3')ch.hidden=true});ok.hidden=false});
 cx.querySelector('.again').addEventListener('click',function(){cart={};render();slots();[].forEach.call(ok.parentNode.children,function(ch){ch.hidden=ch===ok})});
 // loyalty
 var LK='pg-cf-sellos-'+cx.dataset.c,count=0;try{count=+localStorage.getItem(LK)||0}catch(_){}
 function stamps(){cx.querySelectorAll('.stamps li').forEach(function(li,i){li.classList.toggle('on',i<count)});cx.querySelector('.cnt').textContent=count+' / 10';cx.querySelector('.free').hidden=count<10;cx.querySelector('.add').disabled=count>=10;try{localStorage.setItem(LK,count)}catch(_){}}
 stamps();cx.querySelector('.add').addEventListener('click',function(){if(count<10)count++;stamps()});cx.querySelector('.reset').addEventListener('click',function(){count=0;stamps()});
 // cakes
 var f=cx.querySelector('.cake'),d=f.querySelector('[name=d]'),min=now();min.setDate(min.getDate()+2);var iso=min.getFullYear()+'-'+String(min.getMonth()+1).padStart(2,'0')+'-'+String(min.getDate()).padStart(2,'0');d.min=iso;d.value=iso;
 f.addEventListener('submit',function(ev){ev.preventDefault();var good=true;['nm','tel','d'].forEach(function(n){var i=f.querySelector('[name='+n+']');var bad=!i.value.trim()||(n==='d'&&i.value<iso);i.classList.toggle('err',bad);if(bad)good=false});if(!good)return;
  var dt=new Date(d.value+'T12:00').toLocaleDateString('es-ES',{weekday:'long',day:'numeric',month:'long'});
  var ok2=f.querySelector('.ok');ok2.querySelector('.okt').textContent=f.querySelector('[name=p]').value+' · '+f.querySelector('[name=s]').value+' personas · recogida el '+dt;
  [].forEach.call(f.children,function(ch){ch.hidden=ch!==ok2});ok2.hidden=false});
});
})();