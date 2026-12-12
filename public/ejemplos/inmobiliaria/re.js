(function(){
var root=document.documentElement,KEY='pg-re-tema';
function setTheme(t){root.dataset.theme=t;try{localStorage.setItem(KEY,t)}catch(_){}document.querySelectorAll('.tsw-p button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.t===t?'true':'false')})}
var sw=document.getElementById('tsw');
if(sw){var btn=sw.querySelector('.tsw-btn');btn.addEventListener('click',function(){var o=sw.classList.toggle('open');btn.setAttribute('aria-expanded',o)});
sw.querySelectorAll('.tsw-p button').forEach(function(b){b.addEventListener('click',function(){setTheme(b.dataset.t)})});
document.addEventListener('click',function(ev){if(!sw.contains(ev.target)){sw.classList.remove('open');btn.setAttribute('aria-expanded','false')}});
setTheme(root.dataset.theme||'mediterraneo')}
// filters
var grid=document.getElementById('grid');
if(grid){var cards=[].slice.call(grid.querySelectorAll('.card')),order=cards.slice(),filt=document.querySelector('.filters'),st={};
function apply(){var n=0;cards.forEach(function(c){var ok=(!st.area||c.dataset.area===st.area)&&(!st.type||c.dataset.type===st.type)&&(!st.beds||+c.dataset.beds>=+st.beds)&&(!st.price||+c.dataset.price<=+st.price)&&(!st.pool||c.dataset.pool==='1');c.hidden=!ok;if(ok)n++});
document.getElementById('cnt').textContent=n;document.getElementById('empty').hidden=n>0;
var s=filt.querySelector('[data-sort]').value,list=order.slice();if(s)list.sort(function(a,b){return s==='asc'?a.dataset.price-b.dataset.price:b.dataset.price-a.dataset.price});list.forEach(function(c){grid.appendChild(c)})}
function read(scope){scope.querySelectorAll('[data-f]').forEach(function(el){st[el.dataset.f]=el.type==='checkbox'?el.checked:el.value})}
function sync(){filt.querySelectorAll('[data-f]').forEach(function(el){if(el.type==='checkbox')el.checked=!!st.pool;else el.value=st[el.dataset.f]||''})}
filt.addEventListener('change',function(){read(filt);apply()});
filt.querySelector('[data-reset]').addEventListener('click',function(){st={};sync();filt.querySelector('[data-sort]').value='';apply()});
var qs=document.querySelector('.qs');if(qs){qs.querySelector('[data-go]').addEventListener('click',function(){st={};read(qs);sync();apply();document.getElementById('propiedades').scrollIntoView({behavior:'smooth'})})}}
// gallery
var gm=document.getElementById('gmain');
if(gm){document.querySelectorAll('.th').forEach(function(t){t.addEventListener('click',function(){gm.style.opacity=0;setTimeout(function(){gm.removeAttribute('srcset');gm.src=t.dataset.src;gm.alt=t.dataset.alt;gm.style.opacity=1},150);document.querySelectorAll('.th').forEach(function(x){x.classList.toggle('on',x===t)})})})}
// demo forms
document.querySelectorAll('form[data-demo]').forEach(function(f){f.addEventListener('submit',function(ev){ev.preventDefault();var m=f.querySelector('.ok-msg');if(m){m.hidden=false;m.scrollIntoView({block:'nearest',behavior:'smooth'})}})});
})();