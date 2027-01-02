/*@live:a*/
/* ---------- paste a tech req, copy cells from Excel/Sheets, or paste a Google Sheets link ---------- */
const AIURL='https://match.arrowheadcinepoint.com/';/* optional helper, used only for lines the matcher is unsure about. If it is down or out of its daily limit the page works without it */
const PMSG={
  reading:'Reading your sheet...',
  private:"We can't open this sheet. Set it to Anyone with the link can view, or copy the cells and paste them here.",
  wrong:'We can only read Google Sheets links. Copy the cells from your list and paste them here.',
  notlist:"We couldn't find a gear list in that tab. Open the tab with your gear list, copy its link from the address bar and paste it here.",
  big:'That sheet is too big to read here. Copy the cells with your gear list and paste them instead.',
  slow:'Google took too long to answer. Try again, or copy the cells and paste them here.',
  limit:"You've opened a few sheets already. Please wait a few minutes, or copy the cells and paste them here.",
  none:"We couldn't find any gear lines in that. Paste your tech req or gear list, or a Google Sheets link."};
const SHEET_MS=8000,SHEET_BYTES=1048576,SHEET_PER_10MIN=6,MAXPHYS=400;
const CLEAN=/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F\u200B-\u200F\u202A-\u202E\u2066-\u2069\uFEFF]/g;
const clean=s=>String(s==null?'':s).replace(CLEAN,'');
let TQ=null,TQLOG=[],RUN=0;/* kept in memory only: the pasted text and the sheet are never saved in the browser */

/* only https://docs.google.com/spreadsheets/d/<id> is ever opened */
function parseSheetUrl(u){let x;try{x=new URL(u)}catch(e){return null}
  if(x.protocol!=='https:'||x.hostname!=='docs.google.com'||x.username||x.password||x.port)return null;
  const m=x.pathname.match(/^\/spreadsheets\/d\/([A-Za-z0-9_-]{20,100})(?:\/|$)/);if(!m)return null;
  const g=(x.hash.match(/[#&]gid=(\d{1,12})(?!\d)/)||x.search.match(/[?&]gid=(\d{1,12})(?!\d)/)||[])[1]||'';
  return {id:m[1],gid:g,url:'https://docs.google.com/spreadsheets/d/'+m[1]+'/edit'+(g?'#gid='+g:'')}}
function sheetLinks(t){const ok=[],bad=[];
  for(let u of (String(t).match(/https?:\/\/[^\s<>"'`]+/gi)||[])){u=u.replace(/[).,;:!?\]]+$/,'');const sp=parseSheetUrl(u);if(sp){sp.raw=u;ok.push(sp)}else bad.push(u)}
  return {ok,bad}}
function sheetBudget(){const now=Date.now();const a=store.get('ah_sheetn',[]).filter(x=>now-x<600000);if(a.length>=SHEET_PER_10MIN)return false;a.push(now);store.set('ah_sheetn',a);return true}
async function readSheet(sp){
  if(!sheetBudget())throw new Error('limit');
  const ctl=new AbortController(),to=setTimeout(()=>ctl.abort(),SHEET_MS);
  try{
    let r;
    try{r=await fetch('https://docs.google.com/spreadsheets/d/'+sp.id+'/gviz/tq?tqx=out:csv'+(sp.gid?'&gid='+sp.gid:''),{redirect:'manual',credentials:'omit',referrerPolicy:'no-referrer',cache:'no-store',signal:ctl.signal})}
    catch(e){throw new Error(e&&e.name==='AbortError'?'slow':'private')}
    if(r.type==='opaqueredirect'||r.status!==200||!/csv|text\/plain/.test(r.headers.get('content-type')||''))throw new Error('private');
    if((+r.headers.get('content-length')||0)>SHEET_BYTES)throw new Error('big');
    let txt='';
    if(r.body&&r.body.getReader){const rd=r.body.getReader(),dec=new TextDecoder();let n=0;
      try{for(;;){const {done,value}=await rd.read();if(done)break;n+=value.length;if(n>SHEET_BYTES){ctl.abort();throw new Error('big')}txt+=dec.decode(value,{stream:true})}}
      catch(e){throw new Error(e&&e.message==='big'?'big':(e&&e.name==='AbortError'?'slow':'private'))}}
    else{txt=await r.text();if(txt.length>SHEET_BYTES)throw new Error('big')}
    return csvToLines(clean(txt))
  }finally{clearTimeout(to)}}

/* cells copied from Excel or Google Sheets arrive tab-separated */
function tsvRows(t){const rows=[];let row=[],cur='',q=false;
  for(let i=0;i<t.length&&rows.length<MAXPHYS;i++){const ch=t[i];
    if(q){if(ch==='"'&&t[i+1]==='"'){cur+='"';i++}else if(ch==='"')q=false;else cur+=ch==='\n'?' ':ch}
    else if(ch==='"'&&cur==='')q=true;
    else if(ch==='\t'){row.push(cur);cur=''}
    else if(ch==='\n'||ch==='\r'){if(ch==='\r'&&t[i+1]==='\n')i++;row.push(cur);rows.push(row);row=[];cur=''}
    else cur+=ch}
  if(cur||row.length){row.push(cur);rows.push(row)}return rows}
function tableLines(t){if(!/\t/.test(t))return null;const rows=tsvRows(t);
  if(!rows.some(r=>r.filter(c=>String(c).trim()).length>=2))return null;
  return rowsToLines(rows)}

/* read all the lines, a few at a time, so nothing falls off the end */
function readAll(M,text){
  const PRODRE=/\b(c\/o\s*(prod\w*|client)|from\s+(the\s+)?(production|prod|client)|(provided|supplied|brought)\s+by\s+(the\s+)?(production|prod|client)|(production|prod|client)\s+(will\s+)?(provide|provides|supply|supplies|bring|brings))\b|\(\s*(prod|production)\s*\)/i;
  const phys=text.replace(/\r/g,'').split('\n').map(l=>{l=clean(l).slice(0,300);return !l.startsWith(PROD_MARK)&&PRODRE.test(l)?PROD_MARK+l:l});
  const over=phys.slice(MAXPHYS).filter(l=>l.trim()),use=phys.slice(0,MAXPHYS);
  const out={lines:[],crewAsked:[],skippedLines:[],over},use2=[];
  for(const l of use){if(!l.trim())continue;if(SKIP_LINE.test(l))out.skippedLines.push({raw:l.trim(),why:'Marked \u201cno\u201d by the client'});else use2.push(l)}
  for(const r of planList(M,use2,{})){   /* the whole list at once: parts that come with a kit are not charged twice */
    if(r.mark==='crew')out.crewAsked.push(r.raw);
    else if(r.mark==='prod')out.skippedLines.push({raw:r.raw,why:r.why||'Marked production / c/o prod'});
    else if(r.mark==='cons')out.skippedLines.push({raw:r.raw,why:'Production item: usually brought by the client'});
    else if(r.mark==='skipped')out.skippedLines.push({raw:r.raw,why:r.why==='Heading'?'Heading':(/not gear/i.test(r.why||'')?r.why:'Not sure this is gear: Arrowhead will check')});
    else out.lines.push(r)}
  return out}
function mkRow(r){
  const its=(r.items||[]).filter(x=>x.name&&ITEMS[x.name]),inc=r.mark==='included';
  const main=!inc&&its[0]&&its[0].role!=='included'?its[0].name:(!inc&&r.name&&ITEMS[r.name]?r.name:null);
  const options=(r.options||[]).filter(n=>ITEMS[n]);
  if(main&&!options.includes(main))options.unshift(main);
  const sel=(r.mark==='exact'||r.mark==='swap')?main:null,q=Math.max(1,Math.min(999,r.q||1));
  const parts=sel?its.slice(1).filter(x=>x.role!=='included').map(x=>({name:x.name,q:x.q,role:x.role,on:true})):[];
  return {raw:clean(r.raw).trim(),q,q0:q,mark:inc?'included':r.mark,why:r.why||'',options:options.slice(0,4),sel,auto:{sel,mark:inc?'included':r.mark,name:main},open:!inc&&!sel&&!!options.length,parts,
    inc:inc?{w:r.includedWith||'',n:its[0]?its[0].name:null}:null}}
const ptag=(rate,q)=>rate?(q>1?`${peso(rate)} each \u00b7 ${peso(rate*q)} total`:`${peso(rate)} per day`):'';
const partQ=(r,p)=>Math.max(1,Math.min(999,Math.ceil(p.q*r.q/(r.q0||1))));
const skipKind=w=>/production/i.test(w)?'prod':/marked .no/i.test(w)?'no':/not sure this is gear|too many lines/i.test(w)?'maybe':'note';
const kindOf=r=>r.inc?'incl':!r.sel?'ask':(r.sel===r.auto.sel&&r.mark==='exact'?'exact':(r.sel===r.auto.sel&&r.mark==='swap'?'close':'chose'));
const KLAB={exact:'Exact match',close:'Closest we have',chose:'Your pick',ask:'Ask Arrowhead',incl:'Included'};
const rateOf=n=>{const it=ITEMS[n];return it&&it.opts&&it.opts[0]?it.opts[0].p:0};
/*@/live:a*/
const setPst=(msg,err)=>{const e=$('#pst');e.textContent=msg||'';e.className='pst'+(err?' perr':'');e.setAttribute('role',err?'alert':'status')};

async function matchPaste(){
  const seq=++RUN,raw=clean($('#pastet').value).slice(0,60000);
  $('#pres').innerHTML='';$('#padd').classList.add('hide');TQ=null;setPst('');
  if(!raw.trim()){toast('Paste your tech req first');return}
  let text=raw,sheet=null,sheetLines='';
  const L=sheetLinks(raw),otherText=raw.replace(/https?:\/\/\S+/gi,' ').replace(/\s+/g,' ').trim().length>=3;
  if(L.ok.length){
    sheet=L.ok[0];setPst(PMSG.reading);$('#pmatch').disabled=true;
    try{sheetLines=await readSheet(sheet)}catch(e){if(seq===RUN){setPst(PMSG[e.message]||PMSG.private,true);$('#pmatch').disabled=false}return}
    if(seq!==RUN)return;$('#pmatch').disabled=false;
    text=raw.replace(sheet.raw,'\n'+sheetLines+'\n')
  }else if(L.bad.length&&!otherText){setPst(PMSG.wrong,true);return}
  else{const t=tableLines(raw);if(t!=null)text=t}
  const M=makeMatcher(ITEMS),res=readAll(M,text);
  const rows=res.lines.map(mkRow);
  const skipped=res.skippedLines.map(s=>({raw:clean(s.raw).trim(),why:s.why,kind:skipKind(s.why)}));
  for(const l of res.over)skipped.push({raw:l.trim().slice(0,200),why:'Too many lines to match here: Arrowhead will read it',kind:'over'});
  const ask=res.crewAsked.map(c=>clean(c).trim());
  const useful=rows.some(r=>r.sel);
  setPst('');
  if(!rows.length||(sheet&&!useful)){setPst(sheet?PMSG.notlist:PMSG.none,true);return}
  TQ={orig:raw,sheet:sheet?sheet.url:'',read:sheet?sheetLines:'',rows,skipped,crew:ask,ai:false};
  drawPaste();askAI(TQ)}

const tkH=d=>`<svg class="tk${d!=null?' tkg':''}"${d?` style="--d:${d}ms"`:''} viewBox="0 0 12 12" aria-hidden="true" focusable="false"><path pathLength="1" d="M2.4 6.4l2.4 2.4 4.8-5"/></svg>`;
let PSEEN=false,PT0=0;/* the tick draws once, when results first appear. A redraw soon after (the helper check) carries it on from where it was, with a negative delay, instead of cutting it off or replaying it */
const tkD=(t0,pos)=>{if(!t0||pos>5)return null;const d=Math.round(pos*40-(performance.now()-t0));return d>-200?d:null};
function rowHtml(r,i,pos){
  if(r.inc)return `<div class="pr2 k-incl"><div class="praw">${esc(r.raw)}</div><div class="ptop"><span class="bdg b-incl">Included</span><b class="pname">Included with ${esc(r.inc.w)}</b><span class="ppr">no extra charge</span></div><div class="pwhy">This comes with the ${esc(r.inc.w)}, so we do not charge it twice.</div><div class="pact">${r.inc.n&&ITEMS[r.inc.n]?`<button type="button" class="pbt" data-act="incadd" data-i="${i}">I need extra</button>`:''}<button type="button" class="pbt" data-act="rm" data-i="${i}">Remove</button></div></div>`;
  const k=kindOf(r),it=r.sel&&ITEMS[r.sel],p=r.sel?rateOf(r.sel):0;
  const why=k==='chose'?'You changed this':(k==='ask'&&r.options.length&&/^not sure/i.test(r.why)?'We may not carry this exact item. Pick the closest we have, or leave it for Arrowhead to check.':(r.why||(k==='close'?'Closest item we carry':(k==='ask'?'Not on our list':''))));
  const warn=it&&it.max&&r.q>it.max?`<div class="pwarn">You asked for ${r.q}. We list ${it.max} in our stock, so we will add ${it.max} and note the rest for Arrowhead to confirm.</div>`:'';
  const parts=r.sel&&r.parts.some(p=>p.on)?`<ul class="pparts">${r.parts.map((p,j)=>p.on&&ITEMS[p.name]?`<li><span class="pplus">${p.role==='addon'?'Add-on':'Also'}</span><span class="pptn">${partQ(r,p)} × ${esc(p.name)}</span><span class="ppr">${ptag(rateOf(p.name),partQ(r,p))}</span><button type="button" class="plink" data-act="rmpart" data-i="${i}" data-j="${j}" aria-label="Remove ${esc(p.name)}">Remove</button></li>`:'').join('')}</ul>`:'';
  const chips=r.options.filter(n=>n!==r.sel).map(n=>`<button type="button" class="pab" data-act="pick" data-i="${i}" data-n="${esc(n)}">${esc(n)}<small>${rateOf(n)?peso(rateOf(n)):''}</small></button>`).join('');
  const panel=r.open?`<div class="ppanel">${chips?`<div class="palt"><span>${k==='ask'?'Closest we have':'Other options'}:</span>${chips}</div>`:''}<label class="psl"><span>Search any item</span><input type="search" data-psrch="${i}" placeholder="Type an item name" autocomplete="off"></label><div class="psr" id="psr${i}"></div></div>`:'';
  return `<div class="pr2 k-${k}"><div class="praw">${esc(r.raw)}</div><div class="ptop"><span class="bdg b-${k}">${k==='exact'?tkH(tkD(PT0,pos)):''}${KLAB[k]}</span><b class="pname">${r.sel?esc(r.sel):'Arrowhead will check this line'}</b>${p?`<span class="ppr">${ptag(p,it&&it.kind!=='exp'?Math.min(r.q,it.max||r.q):r.q)}</span>`:''}</div>${why?`<div class="pwhy">${esc(why)}</div>`:''}${parts}${warn}
  <div class="pact"><label class="pq">Qty <input type="number" inputmode="numeric" min="1" max="999" value="${r.q}" data-pq="${i}" aria-label="Quantity for ${esc(r.raw)}"></label><button type="button" class="pbt" data-act="chg" data-i="${i}" aria-expanded="${!!r.open}">${r.open?'Close':(r.sel?'Change':'Choose')}</button><button type="button" class="pbt" data-act="rm" data-i="${i}">Remove</button></div>${panel}</div>`}
function drawPaste(){
  if(!TQ){PSEEN=false;PT0=0;$('#pres').innerHTML='';$('#padd').classList.add('hide');return}
  if(!PSEEN)PT0=performance.now();PSEEN=true;
  const R=TQ.rows,cnt={exact:0,close:0,chose:0,ask:0,incl:0};let tot=0;
  for(const r of R){cnt[kindOf(r)]++;if(r.sel){const it=ITEMS[r.sel];if(it&&it.kind!=='exp')tot+=rateOf(r.sel)*Math.min(r.q,it.max||r.q);for(const p of r.parts)if(p.on&&ITEMS[p.name])tot+=rateOf(p.name)*partQ(r,p)}}
  const sum=[['ask','need your answer'],['exact','exact'],['close','closest'],['chose','your picks'],['incl','included']].filter(a=>cnt[a[0]]).map(a=>`<div><b>${cnt[a[0]]}</b> ${a[1]}</div>`).join('');
  let h=`<div class="psum">${sum}<div class="pt">${peso(tot)}<small>list rate per day</small></div></div><p class="lead">Check each line. Arrowhead will confirm availability and your final quote.</p>`;
  if(TQ.sheet)h+=`<details class="pread"><summary>What we read from your sheet (${esc(String(TQ.read.split('\n').filter(Boolean).length))} lines)</summary><pre>${esc(TQ.read)}</pre><p><a href="${esc(TQ.sheet)}" target="_blank" rel="noopener noreferrer">Open your sheet</a></p></details>`;
  if(TQ.ai)h+=`<p class="lead" id="pai">Checking the lines we could not match with our helper…</p>`;
  const rank=r=>kindOf(r)==='ask'?0:kindOf(r)==='incl'?2:1,ord=R.map((r,i)=>i).sort((a,b)=>rank(R[a])-rank(R[b])||a-b);
  let lastRank=-1;
  for(const i of ord){const rk=rank(R[i]);if(rk!==lastRank&&cnt.ask&&rk<2)h+=`<h3 class="psec">${rk===0?'Needs your answer ('+cnt.ask+')':'Ready'}</h3>`;if(rk===2&&lastRank!==2)h+=`<h3 class="psec">Included at no extra charge (${cnt.incl})</h3>`;lastRank=rk;h+=rowHtml(R[i],i,ord.indexOf(i))}
  const grp=(kind,title,note)=>{const L=TQ.skipped.map((s,i)=>[s,i]).filter(a=>kind.includes(a[0].kind));if(!L.length)return '';
    return `<details class="pgrp"${(kind.length===1&&kind[0]==='prod')||kind.includes('maybe')?' open':''}><summary>${title} (${L.length})</summary>${note?`<p class="lead">${note}</p>`:''}${L.map(([s,i])=>`<div class="psk"><span>${esc(s.raw)}<small>${esc(s.why)}</small></span><button type="button" class="pbt" data-act="back" data-i="${i}">${s.kind==='prod'?'Arrowhead supplies this':'Add back'}</button></div>`).join('')}</details>`};
  h+=grp(['prod'],'From production (c/o production)','You said production brings these. We will not add them. Tap to have Arrowhead supply one instead.');
  h+=grp(['maybe','over'],'For Arrowhead to check','We could not tell if these are gear, so we did not match them. They go to Arrowhead with your request. Tap Add back to try matching one.');
  h+=grp(['note','no','gone'],'Skipped lines','These look like notes, dates or greetings. Nothing is deleted: Arrowhead gets them with your request.');
  if(TQ.crew.length)h+=`<details class="pgrp"><summary>Crew you asked for (${TQ.crew.length})</summary><p class="lead">Arrowhead assigns crew. On the next step we suggest the crew your gear needs, and we pass these on.</p>${TQ.crew.map(c=>`<div class="psk"><span>${esc(c)}</span></div>`).join('')}</details>`;
  $('#pres').innerHTML=h;$('#padd').classList.remove('hide');
  const f=TQ.focus;TQ.focus=null;if(f!=null){const el=document.querySelector(`[data-psrch="${f}"]`);if(el)el.focus()}}

/*@live:b*/
function searchItems(q){const t=q.toLowerCase().split(/[^a-z0-9]+/).filter(Boolean);if(!t.length)return [];
  return Object.values(ITEMS).filter(it=>it.kind!=='crew'&&t.every(w=>it.name.toLowerCase().includes(w))).slice(0,6).map(it=>it.name)}
function setPick(i,n){const r=TQ.rows[i];if(!r||!ITEMS[n])return;r.sel=n;r.open=false;r.touched=true;if(!r.options.includes(n))r.options.unshift(n);r.options=r.options.slice(0,4)}
/*@/live:b*/
$('#pres').addEventListener('click',e=>{const b=e.target.closest('[data-act]');if(!b||!TQ)return;const i=+b.dataset.i,a=b.dataset.act;
  if(a==='chg'){const r=TQ.rows[i];r.open=!r.open;if(r.open)TQ.focus=i;drawPaste()}
  else if(a==='pick'){setPick(i,b.dataset.n);drawPaste()}
  else if(a==='rmpart'){const p=TQ.rows[i]&&TQ.rows[i].parts[+b.dataset.j];if(p){p.on=false;drawPaste()}}
  else if(a==='incadd'){const r=TQ.rows[i];if(r&&r.inc&&r.inc.n){r.sel=r.inc.n;r.mark='exact';r.auto={sel:r.sel,mark:'exact',name:r.sel};r.inc=null;r.options=[r.sel];r.touched=true;drawPaste()}}
  else if(a==='rm'){const r=TQ.rows[i];TQ.rows.splice(i,1);TQ.skipped.push({raw:r.raw,why:'Removed by you',kind:'gone',row:r});drawPaste()}
  else if(a==='back'){const s=TQ.skipped[i];if(!s)return;TQ.skipped.splice(i,1);
    if(s.row){s.row.touched=true;TQ.rows.push(s.row)}
    else{const M=makeMatcher(ITEMS),t=s.raw.replace(/^[\s\-*•·]*\(?\s*(x\s*no|no|none|wala)\s*\)\s*/i,'');let o=null;try{o=readLine(M,t,{})}catch(x){}
      const row=o?mkRow(o):mkRow({raw:t,q:1,mark:'unsure',name:null,why:'Not on our list',options:[]});row.raw=clean(s.raw).trim();row.touched=true;TQ.rows.push(row)}
    drawPaste()}});
$('#pres').addEventListener('change',e=>{const t=e.target;if(TQ&&t.dataset.pq!=null){TQ.rows[+t.dataset.pq].q=Math.max(1,Math.min(999,+t.value||1));drawPaste()}});
$('#pres').addEventListener('input',e=>{const t=e.target;if(!TQ||t.dataset.psrch==null)return;const i=+t.dataset.psrch,box=document.getElementById('psr'+i);
  box.innerHTML=searchItems(t.value).map(n=>`<button type="button" class="pab" data-act="pick" data-i="${i}" data-n="${esc(n)}">${esc(n)}<small>${rateOf(n)?peso(rateOf(n)):''}</small></button>`).join('')||(t.value.trim()?'<span class="pnone">Nothing like that on our list. Arrowhead can still look for it.</span>':'')});

/* optional helper: only for lines the matcher could not place AND gave no choices for (a line with choices keeps the shared matcher's answer, same as Dispatch). Never blocks the page */
/*@live:c*/
async function askAI(tq){
  if(!AIURL)return;
  const idx=[];tq.rows.forEach((r,i)=>{if(!r.sel&&!r.inc&&r.mark!=='cons'&&!r.touched&&!r.options.length)idx.push(i)});const take0=idx.slice(0,40);if(!take0.length)return;
  tq.ai=true;drawPaste();
  const names=Object.values(ITEMS).filter(it=>it.kind!=='crew').map(it=>({n:it.name,d:[it.spec,it.inc,it.row&&it.row[2]].filter(Boolean).join('; ').slice(0,110)}));
  const lineOf=i=>{const r=tq.rows[i];return r.raw+(r.options.length?'   [our own guesses: '+r.options.slice(0,3).join(' | ')+']':'')};
  const jobs=[];
  for(let k=0;k<take0.length;k+=20){const take=take0.slice(k,k+20),sent=take.map(i=>tq.rows[i]);
    jobs.push((async()=>{const ctl=new AbortController(),to=setTimeout(()=>ctl.abort(),12000);
      try{const r=await fetch(AIURL,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({lines:take.map(lineOf),names}),signal:ctl.signal});
        if(!r.ok)return;const d=await r.json();if(tq!==TQ)return;
        for(const x of (d&&d.results)||[]){const row=sent[x.i];if(!row||row.touched||row.sel||!Array.isArray(x.matches))continue;
          const ms=x.matches.filter(m=>m&&ITEMS[m.name]);if(!ms.length)continue;
          row.options=[...new Set(ms.map(m=>m.name).concat(row.options))].slice(0,4);row.sel=ms[0].name;row.mark=ms[0].exact?'exact':'swap';
          row.why=String(ms[0].why||'Suggested by our helper').slice(0,120);row.auto={sel:row.sel,mark:row.mark,name:row.sel};row.open=false;row.ai=true}
      }catch(e){}finally{clearTimeout(to)}})())}
  await Promise.all(jobs);tq.ai=false;if(tq===TQ)drawPaste()}

/*@/live:c*/
function openPaste(){RUN++;TQ=null;setPst('');$('#pmatch').disabled=false;$('#pres').innerHTML='';$('#padd').classList.add('hide');openDlg($('#paste'));setTimeout(()=>$('#pastet').focus(),50)}
for(const id of ['pasteb','pasteb2','pasteb3']){const b=document.getElementById(id);if(b)b.addEventListener('click',()=>{if($('#cart').open)$('#cart').close();openPaste()})}
$('#pmatch').addEventListener('click',()=>matchPaste());
/* a Google Sheets link is detected as soon as it is pasted */
$('#pastet').addEventListener('paste',()=>setTimeout(()=>{const t=$('#pastet').value;if(sheetLinks(t).ok.length&&!$('#pmatch').disabled)matchPaste()},60));
function addNote(add){const cur=$('#f_note').value.trim();if(!cur.includes(add)){$('#f_note').value=(cur?cur+'\n':'')+add;form.f_note=$('#f_note').value;store.set('ah_form',form)}}
const capList=(arr,n)=>{let s='',k=0;for(const x of arr){if((s+x).length>n&&k)break;s+=(s?'; ':'')+x;k++}return s+(k<arr.length?' (+'+(arr.length-k)+' more: see the tech req)':'')};
function snapText(tq){
  const L=['--- TECH REQ as the client sent it ---',tq.sheet?'Google Sheet: '+tq.sheet:'',tq.orig.slice(0,3500),'','--- What the client ended up with (line | our first match | final | qty) ---'].filter((x,i)=>x||i>1);
  for(const r of tq.rows){if(r.inc){L.push(`${r.raw} | INCLUDED WITH ${r.inc.w} (no charge)`);continue}const ch=r.sel!==r.auto.sel;const pp=r.parts.filter(p=>p.on).map(p=>partQ(r,p)+' x '+p.name).join(' + ');L.push(`${r.raw} | ${r.auto.sel?r.auto.sel+' ('+(r.auto.mark==='exact'?'exact':'closest')+')':'no match'} | ${r.sel||'ASK ARROWHEAD'}${pp?' + '+pp:''} | ${r.q}${ch?' | CHANGED BY CLIENT':''}`)}
  for(const s of tq.skipped)L.push(`SKIPPED (${s.why}): ${s.raw}`);
  for(const c of tq.crew)L.push('CREW ASKED: '+c);
  return L.join('\n')}
function tqReset(){TQ=null;TQLOG=[];RUN++;$('#pastet').value='';$('#pres').innerHTML='';$('#padd').classList.add('hide')}
function techReqLog(){return TQLOG.length?('\n\n'+TQLOG.join('\n\n')).slice(0,7000):''}
$('#padd').addEventListener('click',()=>{if(!TQ)return;let n=0;const close=[],ask=[],prod=[],short=[],incl=[];
  for(const r of TQ.rows){
    if(!r.sel){ask.push(r.raw);chkAdd(r.raw,r.why||'Not matched');continue}
    const nm=r.sel,it=ITEMS[nm];if(!it)continue;
    if(kindOf(r)==='close')close.push(`${r.raw} → ${nm}`);
    if(it.max&&r.q>it.max){short.push(`${nm}: asked ${r.q}, we list ${it.max}`);chkAdd(`${nm}: ${r.q-it.max} more than we list`,`Asked ${r.q}, we list ${it.max}`)}
    const f=cart.find(x=>x.n===nm);if(f)f.q+=r.q;else cart.push({n:nm,o:0,q:r.q});n++;
    for(const p of r.parts){if(!p.on||!ITEMS[p.name])continue;const pq=partQ(r,p),g=cart.find(x=>x.n===p.name);if(g)g.q+=pq;else cart.push({n:p.name,o:0,q:pq})}}
  for(const r of TQ.rows)if(r.inc)incl.push(`${r.raw} (with ${r.inc.w})`);
  for(const s of TQ.skipped){if(s.kind==='prod')prod.push(s.raw);else if(s.kind==='maybe'||s.kind==='over'){ask.push(s.raw);chkAdd(s.raw,'Not sure this is gear')}}
  clamp();chkSave();
  if(TQ.sheet)addNote('Gear list sheet: '+TQ.sheet);
  if(close.length)addNote('Closest-we-have picks: '+capList(close,500));
    if(TQ.crew.length)addNote('Crew requested: '+capList(TQ.crew,200));
  if(prod.length)addNote('From production: '+capList(prod,300));
  if(incl.length)addNote('Included with a kit, not charged: '+capList(incl,400));
  TQLOG.push(snapText(TQ));TQLOG=TQLOG.slice(-3);
  save();$('#paste').close();$('#pastet').value='';TQ=null;RUN++;drawCart();openDlg($('#cart'));
  toast(`Added ${n} ${n===1?'item':'items'}`+(ask.length?`. ${ask.length} for Arrowhead to check`:''))});

/* the home page hands over a list the client already checked: rebuild it, with every value checked again */
function restoreTQ(s){
  if(!s||typeof s!=='object'||!Array.isArray(s.rows))return null;
  const str=(v,n)=>clean(typeof v==='string'?v:'').slice(0,n),nm=v=>typeof v==='string'&&ITEMS[v]?v:null,int=(v,d)=>{v=Math.round(+v);return v>=1&&v<=999?v:d};
  const rows=s.rows.slice(0,400).map(r=>{if(!r||typeof r!=='object')return null;const raw=str(r.raw,300).trim();if(!raw)return null;
    const q=int(r.q,1),a=r.auto&&typeof r.auto==='object'?r.auto:{},inc=r.inc&&typeof r.inc==='object'?{w:str(r.inc.w,80),n:nm(r.inc.n)}:null;
    return {raw,q,q0:int(r.q0,q),mark:str(r.mark,12)||'unsure',why:str(r.why,200),options:(Array.isArray(r.options)?r.options:[]).map(nm).filter(Boolean).slice(0,4),sel:nm(r.sel),
      auto:{sel:nm(a.sel),mark:str(a.mark,12)||'unsure',name:nm(a.name)},open:false,touched:!!r.touched,
      parts:(Array.isArray(r.parts)?r.parts:[]).slice(0,12).map(p=>p&&typeof p==='object'&&nm(p.name)?{name:p.name,q:int(p.q,1),role:str(p.role,12),on:!!p.on}:null).filter(Boolean),inc}}).filter(Boolean);
  if(!rows.length)return null;
  const sheet=/^https:\/\/docs\.google\.com\/spreadsheets\/d\/[A-Za-z0-9_-]{20,100}\/edit(#gid=\d{1,12})?$/.test(s.sheet||'')?s.sheet:'';
  return {orig:str(s.orig,60000),sheet,read:sheet?str(s.read,60000):'',rows,
    skipped:(Array.isArray(s.skipped)?s.skipped:[]).slice(0,400).map(x=>x&&typeof x==='object'?{raw:str(x.raw,300).trim(),why:str(x.why,160),kind:['prod','no','note','gone','over','maybe'].includes(x.kind)?x.kind:'note'}:null).filter(x=>x&&x.raw),
    crew:(Array.isArray(s.crew)?s.crew:[]).slice(0,100).map(c=>str(c,300).trim()).filter(Boolean),ai:false}}
