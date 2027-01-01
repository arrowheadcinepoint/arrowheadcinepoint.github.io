<script>(function(){var v=document.getElementById('reel'),p=document.getElementById('pz');var rm=matchMedia('(prefers-reduced-motion: reduce)').matches,sd=(navigator.connection||{}).saveData;
var pos=[[5.29,5.96,'40%'],[12.21,13.08,'30%']],cp='';function tick(){var t=v.currentTime,y='0%';for(var i=0;i<pos.length;i++)if(t>=pos[i][0]&&t<pos[i][1])y=pos[i][2];if(y!==cp){cp=y;v.style.objectPosition='50% '+y}if(!v.paused)requestAnimationFrame(tick)}v.addEventListener('play',function(){requestAnimationFrame(tick)});v.addEventListener('seeked',tick);
function go(){var cn=navigator.connection||{};if(rm||sd||/(^|-)2g$/.test(cn.effectiveType||''))return;v.src=innerWidth<761?'video/arrowhead-bumper-480.mp4':'video/arrowhead-bumper-720.mp4';v.play().catch(function(){})}
if(document.readyState==='complete')setTimeout(go,300);else addEventListener('load',function(){setTimeout(go,300)});
p.onclick=function(){if(v.paused){v.play();p.textContent='Pause reel';p.setAttribute('aria-pressed','false')}else{v.pause();p.textContent='Play reel';p.setAttribute('aria-pressed','true')}}})()</script>
<script>(function(){var sec=document.getElementById('work'),pz=document.getElementById('wpz'),hint=document.getElementById('whint'),all=document.getElementById('wall'),more=document.getElementById('wmore');
var lab=all.textContent,rmm=matchMedia('(prefers-reduced-motion: reduce)').matches;
all.onclick=function(){var o=more.hidden;more.hidden=!o;all.setAttribute('aria-expanded',o);all.textContent=o?'Show fewer':lab;if(!o){var r=all.getBoundingClientRect();if(r.top<0||r.bottom>innerHeight)all.scrollIntoView({block:'center',behavior:rmm?'auto':'smooth'});all.focus({preventScroll:true})}};
var vs=[].slice.call(sec.querySelectorAll('video')),arts=[].slice.call(sec.querySelectorAll('.wk')),rm=matchMedia('(prefers-reduced-motion: reduce)').matches,sd=(navigator.connection||{}).saveData;
if(rm||sd||!vs.length){pz.hidden=true;hint.hidden=true;return}
var hov=matchMedia('(hover: hover) and (pointer: fine)'),paused=false,cur=null,raf=0;
function play(v){if(paused)return;if(cur&&cur!==v)cur.pause();if(!v.getAttribute('src'))v.src=v.dataset.src;cur=v;v.play().catch(function(){})}
function stop(v){v.pause();if(cur===v)cur=null}
arts.forEach(function(a){var v=a.querySelector('video');if(!v)return;
a.addEventListener('mouseenter',function(){if(hov.matches)play(v)});a.addEventListener('mouseleave',function(){if(hov.matches)stop(v)});
a.addEventListener('focusin',function(){if(hov.matches)play(v)});a.addEventListener('focusout',function(e){if(hov.matches&&!a.contains(e.relatedTarget))stop(v)})});
function pick(){raf=0;if(hov.matches||paused)return;var mid=innerHeight/2,best=null,bd=1e9;
vs.forEach(function(v){var r=v.getBoundingClientRect();if(!r.height||r.bottom<0||r.top>innerHeight)return;var vis=Math.min(r.bottom,innerHeight)-Math.max(r.top,0);if(vis<r.height*.5)return;var d=Math.abs((r.top+r.bottom)/2-mid);if(d<bd){bd=d;best=v}});
vs.forEach(function(v){if(v!==best)v.pause()});if(best)play(best);else cur=null}
var tm=0;function sched(){if(hov.matches){if(!raf)raf=requestAnimationFrame(pick)}else{clearTimeout(tm);tm=setTimeout(function(){raf=0;pick()},350)}}
addEventListener('scroll',sched,{passive:true});addEventListener('resize',sched);all.addEventListener('click',function(){setTimeout(sched,50)});sched();
if(hov.addEventListener)hov.addEventListener('change',function(){vs.forEach(function(v){v.pause()});cur=null;sched()});
pz.onclick=function(){paused=!paused;pz.textContent=paused?'Play clips':'Pause clips';pz.setAttribute('aria-pressed',paused);if(paused){vs.forEach(function(v){v.pause()});cur=null}else sched()}})()</script>
<script>(function(){var b=document.getElementById('tqmore'),m=document.getElementById('tqsam');if(!b||!m)return;b.onclick=function(){var o=!m.classList.contains('open');m.classList.toggle('open',o);b.setAttribute('aria-expanded',o);b.textContent=o?'Show fewer lines':'See full sample'}})()</script>
<script>(function(){try{sessionStorage.removeItem('tq_handoff')}catch(e){}
var f=document.getElementById('tqf'),t=document.getElementById('tqt'),s=document.getElementById('tqs'),b=document.getElementById('tqb'),sam=document.getElementById('tqsam'),SAMPLE=__SAMPLE__;
function say(m,err){s.textContent=m||'';s.className='pst'+(err?' perr':'');s.setAttribute('role',err?'alert':'status')}
var LP=null,pasted=false;function loadLive(){if(LP)return LP;LP=new Promise(function(ok,no){var x=document.createElement('script');x.src='tq-live.js?v=__LIVEV__';x.onload=ok;x.onerror=function(){LP=null;no()};document.head.appendChild(x)});return LP}
['focus','pointerdown','input','paste'].forEach(function(ev){t.addEventListener(ev,function(){if(window.TQL)return;loadLive().then(function(){if(ev==='paste'||ev==='input'){if(pasted){pasted=false;TQL.paste()}else if(ev==='input')TQL.input()}}).catch(function(){})},{once:true,passive:true})});
t.addEventListener('paste',function(){pasted=true});
function reread(){loadLive().then(function(){TQL.input()}).catch(function(){})}
var tqu=document.getElementById('tqu');if(tqu)tqu.onclick=function(){t.value=SAMPLE;say('');t.focus();reread()};
var ch=document.getElementById('tqchips');if(ch)ch.addEventListener('click',function(e){var c=e.target.closest('[data-add]');if(!c)return;var v=t.value.replace(/\s+$/,'');t.value=(v?v+'\n':'')+c.getAttribute('data-add')+'\n';say('');reread()});
function legacy(v){try{sessionStorage.setItem('tq_handoff',v.slice(0,60000))}catch(x){say('Your browser would not carry the list over. Open Gear and rates and paste it there.',1);return}
b.disabled=true;say('Opening the matcher...');location.href='gear.html'}
f.onsubmit=function(e){e.preventDefault();var v=t.value;
if(!v.trim()){say('Paste your tech req first, or a Google Sheets link.',1);t.focus();return}
var urls=v.match(/https?:\/\/[^\s<>"'`]+/gi)||[],rest=v.replace(/https?:\/\/\S+/gi,' ').replace(/\s+/g,' ').trim();
var ok=urls.some(function(u){return /^https:\/\/docs\.google\.com\/spreadsheets\/d\/[A-Za-z0-9_-]{20,100}(\/|$)/.test(u)});
if(urls.length&&!ok&&rest.length<3){say('We can only read Google Sheets links. Copy the cells from your list and paste them here.',1);t.focus();return}
if(navigator.onLine===false){say("You're offline. Reconnect and try again, or message us your list.",1);return}
say('Reading your list...');loadLive().then(function(){return TQL.submit()}).catch(function(){legacy(v)})};
addEventListener('pageshow',function(e){if(e.persisted){b.disabled=false;say('')}});
var rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
document.getElementById('hbtn').onclick=function(e){e.preventDefault();document.getElementById('tech-req').scrollIntoView({behavior:rm?'auto':'smooth',block:'start'});setTimeout(function(){t.focus({preventScroll:true})},rm?0:450)};
var seen=false;try{seen=!!localStorage.getItem('tq_anim')}catch(e){}
if(sam&&!rm&&!seen&&'IntersectionObserver' in window){sam.classList.add('pre');
var io=new IntersectionObserver(function(en){if(!en[0].isIntersecting)return;io.disconnect();try{localStorage.setItem('tq_anim','1')}catch(e){}
var rows=sam.querySelectorAll('.sr');rows.forEach(function(r,i){setTimeout(function(){r.classList.add('go')},i*140+160)});
setTimeout(function(){sam.classList.add('go-sum')},rows.length*140+260)},{threshold:.35});io.observe(sam)}
})()</script>