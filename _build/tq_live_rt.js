/* ---------- home page: the tech req result you can change ----------
   Loaded only when someone taps the box. It shares the matcher, the sheet reader and the row rules with the gear page,
   so both pages read a list the same way. Nothing here is saved in the browser; "Send to Arrowhead" carries the checked list to the request step for this visit only. */
const LV={t:document.getElementById('tqt'),card:document.getElementById('tqlive'),list:document.getElementById('tql'),grid:document.querySelector('.tqg'),stat:document.getElementById('tqs'),skip:document.getElementById('tqsk')};
let tmr=0,FOCUS=null;
function say(m,err){LV.stat.textContent=m||'';LV.stat.className='pst'+(err?' perr':'');LV.stat.setAttribute('role',err?'alert':'status')}
const drawPaste=()=>draw();

function buildItems(rows){
  const m=parse(rows);for(const k in ITEMS)delete ITEMS[k];
  for(const s of m.sections)for(const b of s.blocks){
    const k=b.kind,h=b.hdr,isP=j=>(k==='matrix'&&j>=2&&j<=5)||(k!=='matrix'&&j===4);
    for(const r of b.rows)if(r.c)for(let j=2;j<=5;j++)if(isP(j)&&/^\d+(\.\d+)?$/.test(r.c[j]))r.c[j]=peso(+r.c[j]);
    for(const r of b.rows){if(r.g||!r.c)continue;const c=r.c,name=c[0];
      const opts=k==='matrix'?[2,3,4,5].map(j=>({l:h[j],p:num(c[j])})):[{l:'',p:num(c[4])}];
      const max=k==='matrix'?1:(k==='std'&&num(c[3])>0?num(c[3]):0);
      ITEMS[name]={name,kind:k,max,opts,sec:s.title,inc:c[1],spec:c[7],op:c[6],ph:null,unit:k==='exp'?'per unit':(k==='crew'?'per person per day':'per day'),hdr:h,row:c}}}}
buildItems(ROWS);

/* read the box: same steps as the gear page, without its dialog */
async function run(raw,sheetOK){
  const seq=++RUN;raw=clean(raw).slice(0,60000);
  if(!raw.trim()){TQ=null;say('');draw();return}
  const L=sheetLinks(raw),other=raw.replace(/https?:\/\/\S+/gi,' ').replace(/\s+/g,' ').trim().length>=3;
  let text=raw,sheet=null,sheetLines='';
  if(L.ok.length){
    if(!sheetOK)return;
    sheet=L.ok[0];say(PMSG.reading);
    try{sheetLines=await readSheet(sheet)}catch(e){if(seq===RUN)say(PMSG[e.message]||PMSG.private,1);return}
    if(seq!==RUN)return;text=raw.replace(sheet.raw,'\n'+sheetLines+'\n')
  }else if(L.bad.length&&!other){if(sheetOK)say(PMSG.wrong,1);return}
  else{const tl=tableLines(raw);if(tl!=null)text=tl}
  const M=makeMatcher(ITEMS),res=readAll(M,text),rows=res.lines.map(mkRow);
  const skipped=res.skippedLines.map(s=>({raw:clean(s.raw).trim(),why:s.why,kind:skipKind(s.why)}));
  for(const l of res.over)skipped.push({raw:l.trim().slice(0,200),why:'Too many lines to match here: Arrowhead will read it',kind:'over'});
  const crew=res.crewAsked.map(c=>clean(c).trim()),useful=rows.some(r=>r.sel);
  if(!rows.length||(sheet&&!useful)){TQ=null;draw();if(sheetOK)say(sheet?PMSG.notlist:PMSG.none,1);else say('');return}
  rows.forEach(r=>r.open=false);
  const nt={orig:raw,sheet:sheet?sheet.url:'',read:sheet?sheetLines:'',rows,skipped,crew,ai:false};
  carry(TQ,nt);TQ=nt;say('');draw();askAI(TQ)}

/* typing again re-reads the list, but keeps the lines the client already changed or removed */
function carry(o,n){if(!o)return;const pool=new Map();
  for(const r of o.rows)if(r.touched||r.q!==r.q0){if(!pool.has(r.raw))pool.set(r.raw,[]);pool.get(r.raw).push(r)}
  n.rows=n.rows.map(r=>{const a=pool.get(r.raw);return a&&a.length?a.shift():r});
  const gone=o.skipped.filter(s=>s.kind==='gone'&&s.row);
  for(const g of gone){const i=n.rows.findIndex(r=>r.raw===g.row.raw);if(i>=0){n.rows.splice(i,1);n.skipped.push(g)}}}

function lineTag(r){const k=kindOf(r),it=r.sel&&ITEMS[r.sel];
  let why=k==='chose'?'You changed this':(k==='ask'&&r.options.length&&/^not sure/i.test(r.why)?'We may not carry this exact item. Pick the closest we have, or leave it for Arrowhead to check.':(r.why||(k==='close'?'Closest item we carry':(k==='ask'?'Not on our list':''))));
  if(it&&it.max&&r.q>it.max)why=(why?why+'. ':'')+'You asked for '+r.q+'. We list '+it.max+', so we add '+it.max+' and note the rest for Arrowhead to confirm.';
  return {k,why}}
const tkH=d=>`<svg class="tk${d!=null?' tkg':''}"${d?` style="--d:${d}ms"`:''} viewBox="0 0 12 12" aria-hidden="true" focusable="false"><path pathLength="1" d="M2.4 6.4l2.4 2.4 4.8-5"/></svg>`;
let SHOWN=false,T0=0;/* see paste_web.js: the tick draws once and survives a quick redraw */
const tkD=(t0,pos)=>{if(!t0||pos>5)return null;const d=Math.round(pos*40-(performance.now()-t0));return d>-200?d:null};
function rowH(r,i,pos){
  if(r.inc)return `<li class="sr lv" data-k="incl"><span class="raw">${esc(r.raw)}</span><span class="nm">Included with ${esc(r.inc.w)}</span><span class="rt">no extra charge</span><span class="tg"><i></i><span>Included. We do not charge it twice.</span></span><span class="ra">${r.inc.n&&ITEMS[r.inc.n]?`<button type="button" class="lnk" data-a="incadd" data-i="${i}">I need extra</button>`:''}<button type="button" class="lnk" data-a="rm" data-i="${i}" aria-label="Remove ${esc(r.raw)}">Remove</button></span></li>`;
  const {k,why}=lineTag(r),it=r.sel&&ITEMS[r.sel],p=r.sel?rateOf(r.sel):0,cnt=it&&it.kind!=='exp'?Math.min(r.q,it.max||r.q):r.q;
  const parts=r.sel&&r.parts.some(x=>x.on)?`<ul class="pp">${r.parts.map((x,j)=>x.on&&ITEMS[x.name]?`<li><span>Also: ${partQ(r,x)} × ${esc(x.name)}</span><button type="button" class="lnk" data-a="rmpart" data-i="${i}" data-j="${j}" aria-label="Remove ${esc(x.name)}">Remove</button></li>`:'').join('')}</ul>`:'';
  const chips=r.options.filter(n=>n!==r.sel).map(n=>`<button type="button" class="alt" data-a="pick" data-i="${i}" data-n="${esc(n)}">${esc(n)}<small>${rateOf(n)?peso(rateOf(n)):''}</small></button>`).join('');
  const panel=r.open?`<div class="pnl">${chips?`<div class="alts"><span class="t5 mut">${k==='ask'?'Closest we have':'Other options'}</span>${chips}</div>`:''}<label class="srch"><span class="t5 mut">Search any item</span><input type="search" data-q="${i}" placeholder="Type an item name" autocomplete="off" enterkeyhint="search"></label><div class="res" id="tqr${i}"></div></div>`:'';
  return `<li class="sr lv" data-k="${k}"><span class="raw">${esc(r.raw)}</span><span class="nm">${r.sel?esc(r.sel):'Arrowhead will check this line'}</span><span class="rt">${p?peso(p*cnt):''}</span><span class="tg"><i></i><span>${k==='exact'?tkH(tkD(T0,pos)):''}${KLAB[k]}${why?' · '+esc(why):''}</span></span>${parts}
  <span class="ra"><span class="qs" role="group" aria-label="Quantity for ${esc(r.raw)}"><button type="button" data-a="dec" data-i="${i}" aria-label="One fewer"${r.q<=1?' disabled':''}>−</button><output>${r.q}</output><button type="button" data-a="inc" data-i="${i}" aria-label="One more"${r.q>=99?' disabled':''}>+</button></span><button type="button" class="lnk" data-a="chg" data-i="${i}" aria-expanded="${!!r.open}">${r.open?'Close':(r.sel?'Change':'Choose')}</button><button type="button" class="lnk" data-a="rm" data-i="${i}" aria-label="Remove ${esc(r.raw)}">Remove</button></span>${panel}</li>`}

function draw(){
  const on=!!(TQ&&TQ.rows.length);LV.card.hidden=!on;LV.grid.classList.toggle('live',on);{const B=document.getElementById('tqb');if(B)B.textContent=on?'Match again':'Match my tech req'}
  const smp=on&&LV.t.dataset.sample==='1';
  {const g=id=>document.getElementById(id);g('tqll').textContent=smp?'Sample result':'Your result';g('tqsn').hidden=!smp;g('tqown').hidden=!smp;g('tqgo').hidden=smp;g('tqhint').hidden=smp;LV.card.classList.toggle('smp',smp)}
  if(!on){SHOWN=false;T0=0;LV.list.innerHTML='';LV.skip.innerHTML='';return}
  if(!SHOWN)T0=performance.now();SHOWN=true;
  const R=TQ.rows,cnt={exact:0,close:0,chose:0,ask:0,incl:0};let tot=0;
  for(const r of R){cnt[kindOf(r)]++;if(r.sel){const it=ITEMS[r.sel];if(it&&it.kind!=='exp')tot+=rateOf(r.sel)*Math.min(r.q,it.max||r.q);for(const p of r.parts)if(p.on&&ITEMS[p.name])tot+=rateOf(p.name)*partQ(r,p)}}
  const bits=[['exact','exact'],['close','closest'],['chose','your picks'],['incl','included'],['ask','need an answer']].filter(a=>cnt[a[0]]).map(a=>cnt[a[0]]+' '+a[1]);
  document.getElementById('tqlc').textContent=R.length+(R.length===1?' line':' lines')+(TQ.ai?' · checking…':'');
  document.getElementById('tqls').textContent=bits.join(', ');
  document.getElementById('tqlt').textContent=peso(tot);
  const rank=r=>kindOf(r)==='ask'?0:kindOf(r)==='incl'?2:1,ord=R.map((r,i)=>i).sort((a,b)=>rank(R[a])-rank(R[b])||a-b);
  LV.list.innerHTML=ord.map((i,pos)=>rowH(R[i],i,pos)).join('');
  const grp=(kinds,title,note,open)=>{const L=TQ.skipped.map((s,i)=>[s,i]).filter(a=>kinds.includes(a[0].kind));if(!L.length)return '';
    return `<details class="pgrp"${open?' open':''}><summary>${title} (${L.length})</summary>${note?`<p class="t5 mut">${note}</p>`:''}${L.map(([s,i])=>`<div class="psk"><span>${esc(s.raw)}<small>${esc(s.why)}</small></span><button type="button" class="lnk" data-a="back" data-i="${i}">${s.kind==='prod'?'Arrowhead supplies this':'Add back'}</button></div>`).join('')}</details>`};
  LV.skip.innerHTML=grp(['prod'],'From production (c/o production)','You said production brings these. We will not add them.',true)+grp(['maybe','over'],'For Arrowhead to check','We could not tell if these are gear. They go to Arrowhead with your request.',true)+grp(['note','no','gone'],'Left out','Notes, dates and greetings. Nothing is deleted: Arrowhead gets these with your request.',false)
    +(TQ.crew.length?`<details class="pgrp"><summary>Crew you asked for (${TQ.crew.length})</summary><p class="t5 mut">Arrowhead assigns crew. We pass these on.</p>${TQ.crew.map(c=>`<div class="psk"><span>${esc(c)}</span></div>`).join('')}</details>`:'');
  if(FOCUS){const f=FOCUS;FOCUS=null;const e=f.q!=null?LV.list.querySelector(`[data-q="${f.q}"]`):LV.list.querySelector(`[data-a="${f.a}"][data-i="${f.i}"]:not([disabled])`)||LV.list.querySelector(`[data-a="chg"][data-i="${f.i}"]`);if(e)e.focus({preventScroll:true})}}

/* taps inside the result */
LV.list.addEventListener('click',e=>{const b=e.target.closest('[data-a]');if(!b||!TQ)return;const i=+b.dataset.i,a=b.dataset.a,r=TQ.rows[i];
  if(a==='chg'){if(!r)return;const o=!r.open;TQ.rows.forEach(x=>x.open=false);r.open=o;FOCUS=o?{q:i}:{a,i};draw()}
  else if(a==='pick'){setPick(i,b.dataset.n);FOCUS={a:'chg',i};draw();say((r&&r.sel?r.sel:'Item')+' chosen')}
  else if(a==='inc'||a==='dec'){if(!r)return;r.q=Math.max(1,Math.min(99,r.q+(a==='inc'?1:-1)));r.touched=true;FOCUS={a,i};draw()}
  else if(a==='rmpart'){const p=r&&r.parts[+b.dataset.j];if(p){p.on=false;draw()}}
  else if(a==='incadd'){if(r&&r.inc&&r.inc.n){r.sel=r.inc.n;r.mark='exact';r.auto={sel:r.sel,mark:'exact',name:r.sel};r.inc=null;r.options=[r.sel];r.touched=true;draw()}}
  else if(a==='rm'){if(!r)return;TQ.rows.splice(i,1);TQ.skipped.push({raw:r.raw,why:'Removed by you',kind:'gone',row:r});say('Removed. You can add it back under Left out.');draw()}});
LV.skip.addEventListener('click',e=>{const b=e.target.closest('[data-a=back]');if(!b||!TQ)return;const i=+b.dataset.i,s=TQ.skipped[i];if(!s)return;TQ.skipped.splice(i,1);
  if(s.row){s.row.touched=true;TQ.rows.push(s.row)}
  else{const M=makeMatcher(ITEMS),t=s.raw.replace(/^[\s\-*•·]*\(?\s*(x\s*no|no|none|wala)\s*\)\s*/i,'');let o=null;try{o=readLine(M,t,{})}catch(x){}
    const row=o?mkRow(o):mkRow({raw:t,q:1,mark:'unsure',name:null,why:'Not on our list',options:[]});row.raw=clean(s.raw).trim();row.touched=true;TQ.rows.push(row)}
  draw()});
LV.list.addEventListener('input',e=>{const t=e.target;if(!TQ||t.dataset.q==null)return;const i=+t.dataset.q,box=document.getElementById('tqr'+i);
  box.innerHTML=searchItems(t.value).map(n=>`<button type="button" class="alt" data-a="pick" data-i="${i}" data-n="${esc(n)}">${esc(n)}<small>${rateOf(n)?peso(rateOf(n)):''}</small></button>`).join('')||(t.value.trim()?'<span class="t5 mut">Nothing like that on our list. Arrowhead can still look for it.</span>':'')});

/* manual matching only: typing or pasting never matches; clearing the box clears the result */
LV.t.addEventListener('input',()=>{if(!LV.t.value.trim()||LV.t.dataset.sample){delete LV.t.dataset.sample;run('',false)}});
document.getElementById('tqown').addEventListener('click',()=>{location.href='gear.html#paste'});

/* hand the checked list to the request step (this visit only) */
function snap(){return {orig:TQ.orig,sheet:TQ.sheet,read:TQ.read,
  rows:TQ.rows.map(r=>({raw:r.raw,q:r.q,q0:r.q0,mark:r.mark,why:r.why,options:r.options,sel:r.sel,auto:r.auto,touched:r.touched,parts:r.parts,inc:r.inc})),
  skipped:TQ.skipped.map(s=>({raw:s.raw,why:s.why,kind:s.kind})),crew:TQ.crew}}
function send(){if(!TQ||!TQ.rows.length){say('Paste your tech req first, or a Google Sheets link.',1);LV.t.focus();return}
  try{sessionStorage.setItem('tq_state',JSON.stringify(snap()))}catch(x){say('Your browser would not carry the list over. Open Gear and rates and paste it there.',1);return}
  const b=document.getElementById('tqgo');b.disabled=true;say('Opening your details…');location.href='gear.html'}
document.getElementById('tqgo').addEventListener('click',send);
addEventListener('pageshow',e=>{if(e.persisted){const b=document.getElementById('tqgo');b.disabled=false;say('')}});

window.TQL={submit(){clearTimeout(tmr);return run(LV.t.value,true).then(()=>{if(!LV.card.hidden)LV.card.scrollIntoView({block:'nearest',behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'})})},
  input(){clearTimeout(tmr);return run(LV.t.value,false)},
  paste(){clearTimeout(tmr);return run(LV.t.value,true)}};
