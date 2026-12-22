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
  const out={lines:[],crewAsked:[],skippedLines:[],over};
  for(let i=0;i<use.length;i+=60){const res=readMessage(M,use.slice(i,i+60).join('\n'),{});
    out.lines.push(...res.lines);out.crewAsked.push(...res.crewAsked);out.skippedLines.push(...res.skippedLines)}
  return out}
function mkRow(r){
  const name=r.name&&ITEMS[r.name]?r.name:null,options=(r.options||[]).filter(n=>ITEMS[n]);
  if(name&&!options.includes(name))options.unshift(name);
  const sel=(r.mark==='exact'||r.mark==='swap')?name:null;
  return {raw:clean(r.raw).trim(),q:Math.max(1,Math.min(99,r.q||1)),mark:r.mark,why:r.why||'',options:options.slice(0,4),sel,auto:{sel,mark:r.mark,name},open:!sel&&!!options.length}}
const skipKind=w=>/production/i.test(w)?'prod':/marked .no/i.test(w)?'no':'note';
const kindOf=r=>!r.sel?'ask':(r.sel===r.auto.sel&&r.mark==='exact'?'exact':(r.sel===r.auto.sel&&r.mark==='swap'?'close':'chose'));
const KLAB={exact:'Exact match',close:'Closest we have',chose:'Your pick',ask:'Ask Arrowhead'};
const rateOf=n=>{const it=ITEMS[n];return it&&it.opts&&it.opts[0]?it.opts[0].p:0};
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

function rowHtml(r,i){
  const k=kindOf(r),it=r.sel&&ITEMS[r.sel],p=r.sel?rateOf(r.sel):0;
  const why=k==='chose'?'You changed this':(k==='ask'&&r.options.length&&/^not sure/i.test(r.why)?'We may not carry this exact item. Pick the closest we have, or leave it for Arrowhead to check.':(r.why||(k==='close'?'Closest item we carry':(k==='ask'?'Not on our list':''))));
  const warn=it&&it.max&&r.q>it.max?`<div class="pwarn">You asked for ${r.q}. We list ${it.max} in our stock, so we will add ${it.max} and note the rest for Arrowhead to confirm.</div>`:'';
  const chips=r.options.filter(n=>n!==r.sel).map(n=>`<button type="button" class="pab" data-act="pick" data-i="${i}" data-n="${esc(n)}">${esc(n)}<small>${rateOf(n)?peso(rateOf(n)):''}</small></button>`).join('');
  const panel=r.open?`<div class="ppanel">${chips?`<div class="palt"><span>${k==='ask'?'Closest we have':'Other options'}:</span>${chips}</div>`:''}<label class="psl"><span>Search any item</span><input type="search" data-psrch="${i}" placeholder="Type an item name" autocomplete="off"></label><div class="psr" id="psr${i}"></div></div>`:'';
  return `<div class="pr2 k-${k}"><div class="praw">${esc(r.raw)}</div><div class="ptop"><span class="bdg b-${k}">${KLAB[k]}</span><b class="pname">${r.sel?esc(r.sel):'Arrowhead will check this line'}</b>${p?`<span class="ppr">${peso(p)}</span>`:''}</div>${why?`<div class="pwhy">${esc(why)}</div>`:''}${warn}
  <div class="pact"><label class="pq">Qty <input type="number" inputmode="numeric" min="1" max="99" value="${r.q}" data-pq="${i}" aria-label="Quantity for ${esc(r.raw)}"></label><button type="button" class="pbt" data-act="chg" data-i="${i}" aria-expanded="${!!r.open}">${r.open?'Close':(r.sel?'Change':'Choose')}</button><button type="button" class="pbt" data-act="rm" data-i="${i}">Remove</button></div>${panel}</div>`}
function drawPaste(){
  if(!TQ){$('#pres').innerHTML='';$('#padd').classList.add('hide');return}
  const R=TQ.rows,cnt={exact:0,close:0,chose:0,ask:0};let tot=0;
  for(const r of R){cnt[kindOf(r)]++;if(r.sel){const it=ITEMS[r.sel];if(it&&it.kind!=='exp')tot+=rateOf(r.sel)*Math.min(r.q,it.max||r.q)}}
  const sum=[['exact','exact'],['close','closest'],['chose','your picks'],['ask','for Arrowhead']].filter(a=>cnt[a[0]]).map(a=>`<div><b>${cnt[a[0]]}</b> ${a[1]}</div>`).join('');
  let h=`<div class="psum">${sum}<div class="pt">${peso(tot)}<small>list rate per day</small></div></div><p class="lead">Check each line. Arrowhead will confirm availability and your final quote.</p>`;
  if(TQ.sheet)h+=`<details class="pread"><summary>What we read from your sheet (${esc(String(TQ.read.split('\n').filter(Boolean).length))} lines)</summary><pre>${esc(TQ.read)}</pre><p><a href="${esc(TQ.sheet)}" target="_blank" rel="noopener noreferrer">Open your sheet</a></p></details>`;
  if(TQ.ai)h+=`<p class="lead" id="pai">Checking the lines we could not match with our helper…</p>`;
  h+=R.map(rowHtml).join('');
  const grp=(kind,title,note)=>{const L=TQ.skipped.map((s,i)=>[s,i]).filter(a=>kind.includes(a[0].kind));if(!L.length)return '';
    return `<details class="pgrp"${kind.length===1&&kind[0]==='prod'?' open':''}><summary>${title} (${L.length})</summary>${note?`<p class="lead">${note}</p>`:''}${L.map(([s,i])=>`<div class="psk"><span>${esc(s.raw)}<small>${esc(s.why)}</small></span><button type="button" class="pbt" data-act="back" data-i="${i}">${s.kind==='prod'?'Arrowhead supplies this':'Add back'}</button></div>`).join('')}</details>`};
  h+=grp(['prod'],'From production (c/o production)','You said production brings these. We will not add them. Tap to have Arrowhead supply one instead.');
  h+=grp(['note','no','gone','over'],'Skipped lines','We left these out of the match. Nothing is deleted: Arrowhead gets them with your request.');
  if(TQ.crew.length)h+=`<details class="pgrp"><summary>Crew you asked for (${TQ.crew.length})</summary><p class="lead">Arrowhead assigns crew. On the next step we suggest the crew your gear needs, and we pass these on.</p>${TQ.crew.map(c=>`<div class="psk"><span>${esc(c)}</span></div>`).join('')}</details>`;
  $('#pres').innerHTML=h;$('#padd').classList.remove('hide');
  const f=TQ.focus;TQ.focus=null;if(f!=null){const el=document.querySelector(`[data-psrch="${f}"]`);if(el)el.focus()}}

function searchItems(q){const t=q.toLowerCase().split(/[^a-z0-9]+/).filter(Boolean);if(!t.length)return [];
  return Object.values(ITEMS).filter(it=>it.kind!=='crew'&&t.every(w=>it.name.toLowerCase().includes(w))).slice(0,6).map(it=>it.name)}
function setPick(i,n){const r=TQ.rows[i];if(!r||!ITEMS[n])return;r.sel=n;r.open=false;r.touched=true;if(!r.options.includes(n))r.options.unshift(n);r.options=r.options.slice(0,4)}
$('#pres').addEventListener('click',e=>{const b=e.target.closest('[data-act]');if(!b||!TQ)return;const i=+b.dataset.i,a=b.dataset.act;
  if(a==='chg'){const r=TQ.rows[i];r.open=!r.open;if(r.open)TQ.focus=i;drawPaste()}
  else if(a==='pick'){setPick(i,b.dataset.n);drawPaste()}
  else if(a==='rm'){const r=TQ.rows[i];TQ.rows.splice(i,1);TQ.skipped.push({raw:r.raw,why:'Removed by you',kind:'gone',row:r});drawPaste()}
  else if(a==='back'){const s=TQ.skipped[i];if(!s)return;TQ.skipped.splice(i,1);
    if(s.row){s.row.touched=true;TQ.rows.push(s.row)}
    else{const M=makeMatcher(ITEMS),t=s.raw.replace(/^[\s\-*•·]*\(?\s*(x\s*no|no|none|wala)\s*\)\s*/i,'');let o=null;try{o=readLine(M,t,{})}catch(x){}
      const row=o?mkRow(o):mkRow({raw:t,q:1,mark:'unsure',name:null,why:'Not on our list',options:[]});row.raw=clean(s.raw).trim();row.touched=true;TQ.rows.push(row)}
    drawPaste()}});
$('#pres').addEventListener('change',e=>{const t=e.target;if(TQ&&t.dataset.pq!=null){TQ.rows[+t.dataset.pq].q=Math.max(1,Math.min(99,+t.value||1));drawPaste()}});
$('#pres').addEventListener('input',e=>{const t=e.target;if(!TQ||t.dataset.psrch==null)return;const i=+t.dataset.psrch,box=document.getElementById('psr'+i);
  box.innerHTML=searchItems(t.value).map(n=>`<button type="button" class="pab" data-act="pick" data-i="${i}" data-n="${esc(n)}">${esc(n)}<small>${rateOf(n)?peso(rateOf(n)):''}</small></button>`).join('')||(t.value.trim()?'<span class="pnone">Nothing like that on our list. Arrowhead can still look for it.</span>':'')});

/* optional helper: only for lines the matcher could not place. Never blocks the page */
async function askAI(tq){
  if(!AIURL)return;
  const idx=[];tq.rows.forEach((r,i)=>{if(!r.sel&&r.mark!=='cons'&&!r.touched)idx.push(i)});const take0=idx.slice(0,40);if(!take0.length)return;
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

function openPaste(){RUN++;TQ=null;setPst('');$('#pmatch').disabled=false;$('#pres').innerHTML='';$('#padd').classList.add('hide');openDlg($('#paste'));setTimeout(()=>$('#pastet').focus(),50)}
for(const id of ['pasteb','pasteb2','pasteb3']){const b=document.getElementById(id);if(b)b.addEventListener('click',()=>{if($('#cart').open)$('#cart').close();openPaste()})}
$('#pmatch').addEventListener('click',()=>matchPaste());
/* a Google Sheets link is detected as soon as it is pasted */
$('#pastet').addEventListener('paste',()=>setTimeout(()=>{const t=$('#pastet').value;if(sheetLinks(t).ok.length&&!$('#pmatch').disabled)matchPaste()},60));
function addNote(add){const cur=$('#f_note').value.trim();if(!cur.includes(add)){$('#f_note').value=(cur?cur+'\n':'')+add;form.f_note=$('#f_note').value;store.set('ah_form',form)}}
const capList=(arr,n)=>{let s='',k=0;for(const x of arr){if((s+x).length>n&&k)break;s+=(s?'; ':'')+x;k++}return s+(k<arr.length?' (+'+(arr.length-k)+' more: see the tech req)':'')};
function snapText(tq){
  const L=['--- TECH REQ as the client sent it ---',tq.sheet?'Google Sheet: '+tq.sheet:'',tq.orig.slice(0,3500),'','--- What the client ended up with (line | our first match | final | qty) ---'].filter((x,i)=>x||i>1);
  for(const r of tq.rows){const ch=r.sel!==r.auto.sel;L.push(`${r.raw} | ${r.auto.sel?r.auto.sel+' ('+(r.auto.mark==='exact'?'exact':'closest')+')':'no match'} | ${r.sel||'ASK ARROWHEAD'} | ${r.q}${ch?' | CHANGED BY CLIENT':''}`)}
  for(const s of tq.skipped)L.push(`SKIPPED (${s.why}): ${s.raw}`);
  for(const c of tq.crew)L.push('CREW ASKED: '+c);
  return L.join('\n')}
function techReqLog(){return TQLOG.length?('\n\n'+TQLOG.join('\n\n')).slice(0,7000):''}
$('#padd').addEventListener('click',()=>{if(!TQ)return;let n=0;const close=[],ask=[],prod=[],short=[];
  for(const r of TQ.rows){
    if(!r.sel){ask.push(r.raw);continue}
    const nm=r.sel,it=ITEMS[nm];if(!it)continue;
    if(kindOf(r)==='close')close.push(`${r.raw} → ${nm}`);
    if(it.max&&r.q>it.max)short.push(`${nm}: asked ${r.q}, we list ${it.max}`);
    const f=cart.find(x=>x.n===nm);if(f)f.q+=r.q;else cart.push({n:nm,o:0,q:r.q});n++}
  for(const s of TQ.skipped)if(s.kind==='prod')prod.push(s.raw);
  clamp();
  if(TQ.sheet)addNote('Gear list sheet: '+TQ.sheet);
  if(close.length)addNote('Closest-we-have picks: '+capList(close,500));
  if(short.length)addNote('Needs more than we list: '+capList(short,300));
  if(TQ.crew.length)addNote('Crew requested: '+capList(TQ.crew,200));
  if(ask.length)addNote('Not matched, please advise: '+capList(ask,600));
  if(prod.length)addNote('From production: '+capList(prod,300));
  TQLOG.push(snapText(TQ));TQLOG=TQLOG.slice(-3);
  save();$('#paste').close();$('#pastet').value='';TQ=null;RUN++;drawCart();openDlg($('#cart'));
  toast(`Added ${n} ${n===1?'item':'items'}`+(ask.length?`. ${ask.length} for Arrowhead to check`:''))});
