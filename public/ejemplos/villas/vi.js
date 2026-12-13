(function(){
var root=document.documentElement,KEY='pg-vi-tipo',blocks=[].slice.call(document.querySelectorAll('.cx'));
function show(k){if(!blocks.some(function(b){return b.dataset.c===k}))k=blocks[0].dataset.c;blocks.forEach(function(b){b.hidden=b.dataset.c!==k});root.dataset.c=k;try{localStorage.setItem(KEY,k)}catch(_){}
document.querySelectorAll('.tsw-p button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.k===k?'true':'false')})}
var sw=document.getElementById('tsw'),btn=sw.querySelector('.tsw-btn');
btn.addEventListener('click',function(){var o=sw.classList.toggle('open');btn.setAttribute('aria-expanded',o)});
sw.querySelectorAll('.tsw-p button').forEach(function(b){b.addEventListener('click',function(){show(b.dataset.k);window.scrollTo({top:0})})});
document.addEventListener('click',function(ev){if(!sw.contains(ev.target)){sw.classList.remove('open');btn.setAttribute('aria-expanded','false')}});
document.querySelectorAll('[data-goto]').forEach(function(b){b.addEventListener('click',function(){show(b.dataset.goto);window.scrollTo({top:0})})});
function eur(v){return Math.round(v).toLocaleString('es-ES')+' €'}
function hash(s){var h=0;for(var i=0;i<s.length;i++)h=(h*31+s.charCodeAt(i))|0;return Math.abs(h)}
var MN=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'],MS=['E','F','M','A','M','J','J','A','S','O','N','D'];
function season(d){var m=d.getMonth()+1;return (m===7||m===8)?'high':(m>=4&&m<=10)?'mid':'low'}
function minN(d){return season(d)==='high'?7:season(d)==='mid'?4:3}
blocks.forEach(function(cx){
 var cfg=JSON.parse(cx.dataset.cfg),ids=Object.keys(cfg.villas);
 // filters (agencia)
 var flt=cx.querySelector('.flt');if(flt){var st={};flt.addEventListener('change',function(){flt.querySelectorAll('[data-f]').forEach(function(el){st[el.dataset.f]=el.type==='checkbox'?el.checked:el.value});var n=0;
  cx.querySelectorAll('.vc').forEach(function(v){var ok=(!st.town||v.dataset.town===st.town)&&(!st.g||+v.dataset.g>=+st.g)&&(!st.pool||v.dataset.pool==='1');v.hidden=!ok;if(ok)n++});cx.querySelector('.empty').hidden=n>0})}
 // guide tabs
 cx.querySelectorAll('.gt').forEach(function(t){t.addEventListener('click',function(){cx.querySelectorAll('.gt').forEach(function(x){x.classList.toggle('on',x===t)});cx.querySelectorAll('.gp').forEach(function(p){p.hidden=p.dataset.i!==t.dataset.i})})});
 var rv=cx.querySelector('.reveal');if(rv)rv.addEventListener('click',function(){cx.querySelector('.pw').textContent='Olivo2027!';rv.outerHTML='<small class="muted">(en la web real, solo visible con el código de reserva)</small>'});
 // booking
 var bk=cx.querySelector('.bki');
 if(bk){var vid=ids[0],ci=null,co=null,today=new Date();today.setHours(0,0,0,0);var view=new Date(today.getFullYear(),today.getMonth(),1),minView=new Date(view),grid=cx.querySelector('.cal-g');
  var vsel=cx.querySelector('.vsel'),gsel=cx.querySelector('.gsel'),go=cx.querySelector('.go');
  function V(){return cfg.villas[vid]}
  function rate(d){var v=V();return v[season(d)]}
  function booked(d){return hash(vid+Math.floor((d-new Date(2026,0,1))/864e5/4))%10<3}
  function key(d){return d.getTime()}
  function cal(){cx.querySelector('.cal-m').textContent=MN[view.getMonth()]+' '+view.getFullYear();cx.querySelector('.prev').disabled=view<=minView;
   grid.innerHTML=['L','M','X','J','V','S','D'].map(function(x){return '<span class="dn">'+x+'</span>'}).join('');
   var first=(view.getDay()+6)%7;for(var i=0;i<first;i++)grid.appendChild(document.createElement('span'));
   var days=new Date(view.getFullYear(),view.getMonth()+1,0).getDate();
   for(var dd=1;dd<=days;dd++){var d=new Date(view.getFullYear(),view.getMonth(),dd),b=document.createElement('button');b.type='button';
    var past=d<today,bkd=!past&&booked(d),cls='cd'+(past?' past':bkd?' bk2':'');
    if(ci&&key(d)===key(ci))cls+=' s';if(co&&key(d)===key(co))cls+=' e';if(ci&&co&&d>ci&&d<co)cls+=' in';
    b.className=cls;b.disabled=past||(bkd&&!(ci&&!co&&d>ci));b.innerHTML=dd+'<small>'+rate(d)+'€</small>';
    (function(d){b.addEventListener('click',function(){pick(d)})})(d);grid.appendChild(b)}
   cx.querySelector('.rules').textContent='Estancia mínima: 3 noches en invierno, 4 en primavera y otoño, 7 en julio y agosto.'}
  function freeBetween(a,b){for(var d=new Date(a);d<b;d.setDate(d.getDate()+1))if(booked(d))return false;return true}
  function pick(d){if(!ci||co||d<=ci){ci=d;co=null}else{var n=Math.round((d-ci)/864e5);if(!freeBetween(ci,d)){ci=d;co=null}else if(n<minN(ci)){var m=new Date(ci);m.setDate(m.getDate()+minN(ci));if(freeBetween(ci,m))co=m;else{ci=d;co=null}}else co=d}cal();price()}
  function price(){var v=V();cx.querySelector('.s-n').textContent=v.n+' · '+v.town;gsel.innerHTML='';for(var g=1;g<=v.g;g++){var o=document.createElement('option');o.textContent=g+(g===1?' huésped':' huéspedes');if(g===Math.min(4,v.g))o.selected=true;gsel.appendChild(o)}
   var sl=cx.querySelector('.sl'),cmp=cx.querySelector('.cmp');
   if(!ci||!co){sl.innerHTML='<div><dt>Precio por noche</dt><dd>desde '+v.low+' €</dd></div><div><dt>Limpieza final</dt><dd>'+v.clean+' €</dd></div>';cx.querySelector('.tot b').textContent='–';cx.querySelector('.dep').textContent='Fianza reembolsable: '+eur(v.dep);cx.querySelector('.s-dates').textContent=ci?'Ahora elige el día de salida':'Elige llegada y salida en el calendario';go.disabled=true;go.textContent='Elige fechas';if(cmp)cmp.style.opacity=.5;return}
   var n=0,sum=0;for(var d=new Date(ci);d<co;d.setDate(d.getDate()+1)){n++;sum+=rate(d)}var tot=sum+v.clean;
   var f={weekday:'short',day:'numeric',month:'short'};cx.querySelector('.s-dates').textContent=ci.toLocaleDateString('es-ES',f)+' → '+co.toLocaleDateString('es-ES',f)+' · '+n+' noches';
   sl.innerHTML='<div><dt>'+n+' noches (media '+Math.round(sum/n)+' €)</dt><dd>'+eur(sum)+'</dd></div><div><dt>Limpieza final</dt><dd>'+v.clean+' €</dd></div><div><dt>Comisión de reserva</dt><dd>0 €</dd></div>';
   cx.querySelector('.tot b').textContent=eur(tot);cx.querySelector('.dep').textContent='Fianza reembolsable aparte: '+eur(v.dep)+' · Pago: 30 % al reservar';
   if(cmp){var plat=tot*1.15;cmp.style.opacity=1;cx.querySelector('.c-d').textContent=eur(tot);cx.querySelector('.c-p').textContent=eur(plat);cx.querySelector('.c-s').textContent=eur(plat-tot);cx.querySelector('.b1').style.width=(tot/plat*100)+'%';cx.querySelector('.b2').style.width='100%'}
   go.disabled=false;go.textContent='Reservar · '+eur(tot);go._t=tot;go._n=n}
  cx.querySelector('.prev').addEventListener('click',function(){view.setMonth(view.getMonth()-1);cal()});cx.querySelector('.next').addEventListener('click',function(){view.setMonth(view.getMonth()+1);cal()});
  function setV(id){vid=id;ci=co=null;if(vsel)vsel.value=id;cal();price()}
  if(vsel)vsel.addEventListener('change',function(){setV(vsel.value)});
  cx.querySelectorAll('.pickv').forEach(function(b){b.addEventListener('click',function(){setV(b.dataset.v);cx.querySelector('[id$=-reservar]').scrollIntoView({behavior:'smooth'})})});
  go.addEventListener('click',function(){var w=cx.querySelector('.who');if(!w.value.trim()){w.classList.add('err');w.focus();return}w.classList.remove('err');
   var ok=cx.querySelector('.sum .ok'),f={day:'numeric',month:'long'};ok.querySelector('.okt').textContent=V().n+' · '+ci.toLocaleDateString('es-ES',f)+' – '+co.toLocaleDateString('es-ES',f)+' · '+gsel.value+' · '+eur(go._t);
   [].forEach.call(ok.parentNode.children,function(ch){if(ch!==ok&&!ch.classList.contains('s-n'))ch.hidden=true});ok.hidden=false});
  cal();price()}
 // owner calculator
 var cf=cx.querySelector('.cf');if(cf){var ADR={'Moraira':210,'Jávea':200,'Calpe':170,'Benissa':175,'Dénia':165},SEAS=[.35,.35,.45,.6,.7,.9,1.45,1.6,.95,.65,.4,.45],OCC=[.35,.35,.45,.6,.65,.8,.95,.97,.8,.6,.4,.45];
  function run(){var v=function(n){return cf.querySelector('[name='+n+']')},bed=+v('bed').value,base=ADR[v('town').value]*(0.55+bed*0.15)*(+v('pool').value)*(+v('view').value),weeks=+v('weeks').value,plan=+cf.querySelector('[name=plan]:checked').value;
   cf.querySelector('.wk').textContent=weeks;var order=[7,6,8,5,9,4,3,10,2,11,0,1],avail=new Array(12).fill(0),left=weeks*7;
   order.forEach(function(m){var take=Math.min(left,30);avail[m]=take;left-=take});
   var nights=0,gross=0,per=[];for(var m=0;m<12;m++){var n=avail[m]*OCC[m],g=n*base*SEAS[m];nights+=n;gross+=g;per.push(g)}
   var fee=gross*plan,net=gross-fee,mx=Math.max.apply(null,per)||1;
   cx.querySelector('.c-net').textContent=eur(net);cx.querySelector('.c-gross').textContent=eur(gross);cx.querySelector('.c-n').textContent=Math.round(nights);cx.querySelector('.c-adr').textContent=eur(nights?gross/nights:0);cx.querySelector('.c-fee').textContent='− '+eur(fee);
   cx.querySelector('.months').innerHTML=per.map(function(g,i){return '<i data-m="'+MS[i]+'" style="height:'+Math.max(3,g/mx*100)+'%"></i>'}).join('')}
  cf.addEventListener('input',run);cf.addEventListener('change',run);run()}
 cx.querySelectorAll('form[data-demo]').forEach(function(f){f.addEventListener('submit',function(ev){ev.preventDefault();f.querySelector('.ok-msg').hidden=false})});
});
var start=null;try{start=new URLSearchParams(location.search).get('tipo')||localStorage.getItem(KEY)}catch(_){}show(start||blocks[0].dataset.c);
})();