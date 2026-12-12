(function(){
var root=document.documentElement,KEY='pg-rs-concepto',blocks=[].slice.call(document.querySelectorAll('.cx'));
function show(k){var ok=blocks.some(function(b){return b.dataset.c===k});if(!ok)k=blocks[0].dataset.c;
blocks.forEach(function(b){b.hidden=b.dataset.c!==k});root.dataset.c=k;try{localStorage.setItem(KEY,k)}catch(_){}
document.querySelectorAll('.tsw-p button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.k===k?'true':'false')})}
var start=null;try{start=new URLSearchParams(location.search).get('concepto')||localStorage.getItem(KEY)}catch(_){}
show(start||blocks[0].dataset.c);
var sw=document.getElementById('tsw'),btn=sw.querySelector('.tsw-btn');
btn.addEventListener('click',function(){var o=sw.classList.toggle('open');btn.setAttribute('aria-expanded',o)});
sw.querySelectorAll('.tsw-p button').forEach(function(b){b.addEventListener('click',function(){show(b.dataset.k);window.scrollTo({top:0})})});
document.addEventListener('click',function(ev){if(!sw.contains(ev.target)){sw.classList.remove('open');btn.setAttribute('aria-expanded','false')}});
// today label
var td=new Date(),lbl='Hoy, '+td.toLocaleDateString('es-ES',{weekday:'long',day:'numeric',month:'long'});
document.querySelectorAll('[data-today]').forEach(function(el){el.textContent=lbl});
blocks.forEach(function(cx){
 // tabs
 cx.querySelectorAll('.tab').forEach(function(t){t.addEventListener('click',function(){cx.querySelectorAll('.tab').forEach(function(x){x.classList.toggle('on',x===t)});cx.querySelectorAll('[data-panel]').forEach(function(p){p.hidden=p.dataset.panel!==t.dataset.tab})})});
 // allergen filter
 var off={};cx.querySelectorAll('.chip').forEach(function(c){c.addEventListener('click',function(){var a=c.dataset.al;off[a]=!off[a];c.setAttribute('aria-pressed',off[a]?'true':'false');
  cx.querySelectorAll('.dish').forEach(function(d){var al=d.dataset.al?d.dataset.al.split(','):[];d.hidden=al.some(function(x){return off[x]})})})});
 // language
 cx.querySelectorAll('[data-lang]').forEach(function(b){b.addEventListener('click',function(){root.classList.toggle('en',b.dataset.lang==='en');document.querySelectorAll('[data-lang]').forEach(function(x){x.setAttribute('aria-pressed',x.dataset.lang===b.dataset.lang?'true':'false')})})});
 // booking
 var f=cx.querySelector('.book');if(f){var d=f.querySelector('[name=d]'),closed=f.dataset.closed.split(',').map(Number),slot=null,iso=function(x){return new Date(x.getTime()-x.getTimezoneOffset()*6e4).toISOString().slice(0,10)};
  var t=new Date();d.min=iso(t);while(closed.indexOf(t.getDay())>-1)t.setDate(t.getDate()+1);d.value=iso(t);
  function chk(){var day=new Date(d.value+'T12:00').getDay(),c=closed.indexOf(day)>-1;f.querySelector('.closed').hidden=!c;return !c}
  d.addEventListener('change',chk);
  f.querySelectorAll('.slot').forEach(function(s){s.addEventListener('click',function(){slot=s.dataset.t;f.querySelectorAll('.slot').forEach(function(x){x.classList.toggle('on',x===s)})})});
  f.addEventListener('submit',function(ev){ev.preventDefault();var ok=chk();['nm','tel'].forEach(function(n){var i=f.querySelector('[name='+n+']');i.classList.toggle('err',!i.value.trim());if(!i.value.trim())ok=false});
   var sl=f.querySelector('.slots');sl.classList.toggle('err',!slot);if(!slot)ok=false;if(!ok)return;
   var dt=new Date(d.value+'T12:00').toLocaleDateString('es-ES',{weekday:'long',day:'numeric',month:'long'}),n=f.querySelector('[name=n]').value;
   f.querySelector('.cmsg').textContent='Mesa para '+n+' · '+dt+' · '+slot;[].forEach.call(f.children,function(ch){if(!ch.classList.contains('conf'))ch.hidden=true});f.querySelector('.conf').hidden=false})}
 cx.querySelectorAll('form[data-demo]').forEach(function(fm){fm.addEventListener('submit',function(ev){ev.preventDefault();fm.querySelector('.ok-msg').hidden=false})});
});
})();