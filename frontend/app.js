
'use strict';
const $=id=>document.getElementById(id);
const categories=[['Wallet','i-wallet','Wallets and cards'],['Phone','i-phone','Phones and cases'],['Keys','i-keys','Keys and keyrings'],['Backpack','i-backpack','Bags and backpacks'],['Laptop','i-laptop','Laptops and tablets'],['Charger','i-laptop','Chargers and cables'],['Jacket','i-shirt','Jackets and coats'],['Clothing','i-shirt','Clothing and accessories'],['Book','i-book','Books and notebooks'],['Umbrella','i-tag','Umbrellas'],['Bottle','i-tag','Water bottles'],['Other','i-tag','Other belongings']];
const colors=[['Black','#242428'],['White','#f5f3ef'],['Gray','#9fa0a3'],['Red','#c30b2d'],['Dark Red','#791c27'],['Light Red','#e8a5a9'],['Blue','#326aae'],['Dark Blue','#233e72'],['Light Blue','#a8c7e9'],['Green','#628664'],['Dark Green','#375c43'],['Light Green','#b1d0b2'],['Yellow','#dfb84e'],['Dark Yellow','#b1852a'],['Light Yellow','#f5df92'],['Pink','#e48caa'],['Dark Pink','#9f4971'],['Light Pink','#f5c5d3'],['Brown','#896b56'],['Silver','#b8bfc4'],['Gold','#c8a34d']];
const buildings=['University Library','Sequoia Hall','Bayramian Hall','Education Building','Sierra Hall','Jerome Richfield Hall','Manzanita Hall','Jacaranda Hall','Sagebrush Hall','University Student Union','Student Recreation Center','Redwood Hall'];
const nearby=[['University Library','Sequoia Hall'],['University Library','Bayramian Hall'],['Sierra Hall','Jerome Richfield Hall'],['Sierra Hall','Manzanita Hall'],['Jacaranda Hall','Sagebrush Hall'],['University Student Union','Student Recreation Center'],['Student Recreation Center','Redwood Hall']];
const icons=id=>`<svg aria-hidden="true"><use href="#${id}"></use></svg>`;
const safe=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const STORE='matafound-csun-ui-2026-reports';
let sessionReports = [];
function storage(){try{const v=JSON.parse(localStorage.getItem(STORE)||'[]');return Array.isArray(v)?v:sessionReports}catch(_){return sessionReports}}
function saveStorage(reports){sessionReports=reports;try{localStorage.setItem(STORE,JSON.stringify(reports))}catch(_){}return true}
let kind='lost',selectedCategory='',selectedColor='',selectedLocations=[],twoLocations=false,lastReport=null;
function refreshCount(){$('report-count').textContent=storage().length}
function go(page){document.querySelectorAll('.page').forEach(e=>e.classList.toggle('active',e.id==='page-'+page));document.body.classList.toggle('on-home',page==='home');document.querySelectorAll('.nav-link').forEach(e=>e.classList.toggle('active',e.dataset.nav===page||(page==='form'&&e.dataset.nav===kind)));if(page==='reports')renderReports();if(page==='results')renderResults();window.scrollTo(0,0)}
function startReport(type){kind=type;selectedCategory='';selectedColor='';selectedLocations=[];twoLocations=false;$('report-form').reset();$('form-error').classList.remove('visible');$('form-heading').innerHTML=type==='lost'?'Report a <em>lost item.</em>':'Report a <em>found item.</em>';$('form-subheading').textContent=type==='lost'?'Enter the details of the item you lost.':'Enter the details of the item you found.';$('sidebar-heading').innerHTML=type==='lost'?'Lost item<br>report':'Found item<br>report';$('sidebar-description').textContent=type==='lost'?'Add the information you remember.':'Describe the item and where you found it.';$('paper-heading').textContent=type==='lost'?'Lost item details':'Found item details';$('location-heading').innerHTML=(type==='lost'?'Where did you lose it?':'Where did you find it?')+' <span style="color:#C8102E">*</span>';$('date-heading').innerHTML=(type==='lost'?'Date lost':'Date found')+' <span style="color:#C8102E">*</span>';$('hint-category').textContent='Select an item category.';$('hint-color').textContent='Choose the closest color.';$('hint-location').textContent=type==='lost'?'Select one or two possible locations.':'Select the location where you found it.';$('hint-date').textContent='Select the date.';$('hint-description').textContent='Add a short description.';$('hint-features').textContent='Add a detail that helps confirm ownership.';$('report-description').placeholder=type==='lost'?'Black backpack with a front pocket and silver zipper':'Black backpack found near the library entrance';$('report-features').placeholder=type==='lost'?'Small sticker inside the front pocket':'Name written inside the bag';$('two-option').style.display=type==='lost'?'flex':'none';$('two-switch').classList.remove('on');$('two-switch').setAttribute('aria-checked','false');$('report-date').value=new Date().toISOString().slice(0,10);renderCategories();renderColors();renderLocations();go('form')}
function renderCategories(){$('category-options').innerHTML=categories.map(([name,icon,hint])=>`<button type="button" class="choice-card ${selectedCategory===name?'selected':''}" aria-pressed="${selectedCategory===name}" onclick="chooseCategory(${JSON.stringify(name).replace(/"/g,'&quot;')})">${icons(icon)}<span>${safe(name)}</span><small>${safe(hint)}</small></button>`).join('')}
function chooseCategory(v){selectedCategory=v;renderCategories()}
function renderColors(){$('color-options').innerHTML=colors.map(([c,hex])=>`<button type="button" class="color-choice ${selectedColor===c?'selected':''}" aria-pressed="${selectedColor===c}" onclick="chooseColor(${JSON.stringify(c).replace(/"/g,'&quot;')})"><span class="swatch" style="background:${hex}"></span>${safe(c)}</button>`).join('')}
function chooseColor(v){selectedColor=v;renderColors()}
function toggleTwoLocations(){twoLocations=!twoLocations;$('two-switch').classList.toggle('on',twoLocations);$('two-switch').setAttribute('aria-checked',String(twoLocations));if(!twoLocations&&selectedLocations.length>1)selectedLocations=selectedLocations.slice(0,1);renderLocations()}
function chooseLocation(c){if(selectedLocations.includes(c))selectedLocations=selectedLocations.filter(x=>x!==c);else if(selectedLocations.length<(kind==='lost'&&twoLocations?2:1))selectedLocations.push(c);renderLocations()}
function renderLocations(){const max=kind==='lost'&&twoLocations?2:1;$('location-options').innerHTML=buildings.map(c=>`<button type="button" class="location-choice ${selectedLocations.includes(c)?'selected':''}" aria-pressed="${selectedLocations.includes(c)}" ${selectedLocations.length>=max&&!selectedLocations.includes(c)?'disabled':''} onclick="chooseLocation(${JSON.stringify(c).replace(/"/g,'&quot;')})">${safe(c)}</button>`).join('');$('loc-count').textContent=twoLocations&&kind==='lost'?`Select two locations. ${selectedLocations.length} selected.`:`${selectedLocations.length} of 1 selected.`}
function submitReport(ev){ev.preventDefault();let description=$('report-description').value.trim(),date=$('report-date').value;if(!selectedCategory||!selectedColor||selectedLocations.length!==(twoLocations&&kind==='lost'?2:1)||!date||!description){$('form-error').textContent='Please select the category, color, location, date and enter a description.';$('form-error').classList.add('visible');$('form-error').scrollIntoView({block:'center',behavior:'smooth'});return}let item={id:Date.now(),type:kind,category:selectedCategory,color:selectedColor,locations:[...selectedLocations],date,brand:$('report-brand').value.trim(),description,privateFeatures:$('report-features').value.trim(),createdAt:new Date().toISOString()};let all=storage();all.unshift(item);if(!saveStorage(all))return;lastReport=item;refreshCount();go('results');toast('Report saved')}
function isNearby(a,b){return nearby.some(pair=>(pair[0]===a&&pair[1]===b)||(pair[1]===a&&pair[0]===b))}
function locationScore(lost,found){const locs=lost.locations||[],f=found.locations?.[0];if(!f)return 0;if(locs.length===1)return locs[0]===f?30:isNearby(locs[0],f)?20:0;if(locs.length===2)return locs.includes(f)?15:locs.some(l=>isNearby(l,f))?7.5:0;return 0}
function colorScore(a,b){a=(a||'').toLowerCase();b=(b||'').toLowerCase();if(!a||!b)return 0;if(a===b)return 10;const fam=['red','green','blue','yellow','pink'];for(const c of fam){let values=[c,'light '+c,'dark '+c];if(values.includes(a)&&values.includes(b))return 7}if((a==='black'&&fam.some(c=>b==='dark '+c))||(b==='black'&&fam.some(c=>a==='dark '+c)))return 7;if((a==='white'&&fam.some(c=>b==='light '+c))||(b==='white'&&fam.some(c=>a==='light '+c)))return 7;return 0}
function dateScore(l,f){const a=new Date(l.date+'T12:00:00'),b=new Date(f.date+'T12:00:00'),days=Math.round((b-a)/86400000);return days<0?0:Math.max(0,25*(1-.05*days))}
const tokenize=s=>String(s||'').toLowerCase().replace(/[^a-z0-9 ]/g,' ').split(/\s+/).filter(x=>x.length>1);
function wordSimilarity(a,b){let x=tokenize(a),y=tokenize(b);if(!x.length||!y.length)return 0;const m=new Map(),n=new Map();x.forEach(t=>m.set(t,(m.get(t)||0)+1));y.forEach(t=>n.set(t,(n.get(t)||0)+1));let dot=0,aa=0,bb=0;for(const [k,v] of m){dot+=v*(n.get(k)||0);aa+=v*v}for(const v of n.values())bb+=v*v;return Math.max(0,Math.min(1,dot/Math.sqrt(aa*bb)))}
function distance(a,b){if(Math.abs(a.length-b.length)>2)return 99;let prev=Array.from({length:b.length+1},(_,i)=>i);for(let i=1;i<=a.length;i++){let row=[i];for(let j=1;j<=b.length;j++)row[j]=Math.min(row[j-1]+1,prev[j]+1,prev[j-1]+(a[i-1]===b[j-1]?0:1));prev=row}return prev[b.length]}
function matchScore(left,right){const lost=left.type==='lost'?left:right,found=left.type==='found'?left:right;if(lost.category?.toLowerCase()!==found.category?.toLowerCase())return null;if(new Date(found.date)<new Date(lost.date))return null;const loc=locationScore(lost,found),color=colorScore(lost.color,found.color),date=dateScore(lost,found),desc=15*wordSimilarity(lost.description,found.description);const ua=(lost.privateFeatures||'').trim().toLowerCase(),ub=(found.privateFeatures||'').trim().toLowerCase();const uf=!ua||!ub?0:20*(distance(ua,ub)<=2?1:wordSimilarity(ua,ub));return {total:+(loc+color+date+desc+uf).toFixed(2),loc,color,date,desc,uf}}
function selectResultReport(id){lastReport=storage().find(x=>String(x.id)===String(id))||null;renderResults()}
function itemSummary(r){return `${r.color||'Unspecified'} ${r.category||'item'}`}
function reportMarkup(r){
 const ico=categories.find(c=>c[0].toLowerCase()===String(r.category).toLowerCase())?.[1]||'i-tag';
 const loc=Array.isArray(r.locations)?r.locations.join(' or '):'';
 return `<div class="source-heading"><span class="source-kicker">REPORT BEING MATCHED</span><span class="source-type">${r.type==='lost'?'LOST ITEM':'FOUND ITEM'}</span></div>
 <div class="source-icon">${icons(ico)}</div>
 <h3 class="source-title">${safe(itemSummary(r))}</h3>
 <div class="source-details"><div><span>Category</span><strong>${safe(r.category)}</strong></div><div><span>Location</span><strong>${safe(loc)}</strong></div><div><span>Date ${r.type==='lost'?'lost':'found'}</span><strong>${safe(r.date)}</strong></div>${r.brand?`<div><span>Brand</span><strong>${safe(r.brand)}</strong></div>`:''}</div>
 <div class="source-description"><span>Description</span><p>${safe(r.description)}</p></div>`;
}
function renderResults(){
 const all=storage();
 if(lastReport&&!all.some(x=>String(x.id)===String(lastReport.id)))lastReport=null;
 if(!lastReport)lastReport=all.find(x=>x.type==='lost')||all[0]||null;
 const picker=$('report-picker'),source=$('selected-report'),grid=$('results-grid');
 if(!lastReport){
  $('results-heading').textContent='No reports yet';
  $('results-info').textContent='Add a report or load example reports to get started.';
  picker.innerHTML='';source.innerHTML='';source.style.display='none';
  grid.innerHTML=`<div class="empty"><div class="empty-icon">${icons('i-search')}</div><h2>No reports to compare</h2><p>Add lost or found items to see possible matches.</p><button class="btn primary" onclick="startReport('lost')">Report Lost Item ${icons('i-arrow')}</button></div>`;
  return;
 }
 source.style.display='block';source.innerHTML=reportMarkup(lastReport);
 picker.innerHTML=`<div class="picker-heading">SELECT A REPORT <span>${all.length} ${all.length===1?'report':'reports'}</span></div><div class="picker-items">${all.map(r=>`<button class="report-chip ${String(lastReport.id)===String(r.id)?'active':''}" type="button" aria-pressed="${String(lastReport.id)===String(r.id)}" onclick="selectResultReport(${JSON.stringify(r.id)})"><span class="chip-type">${r.type==='lost'?'LOST':'FOUND'}</span><strong>${safe(itemSummary(r))}</strong></button>`).join('')}</div>`;
 const opposite=all.filter(r=>String(r.id)!==String(lastReport.id)&&r.type!==lastReport.type);
 const ranked=opposite.map(item=>({item,score:matchScore(lastReport,item)})).filter(x=>x.score&&x.score.total>=65).sort((a,b)=>b.score.total-a.score.total||b.score.uf-a.score.uf||b.score.loc-a.score.loc||b.score.date-a.score.date||b.score.desc-a.score.desc||b.score.color-a.score.color).slice(0,3);
 $('results-heading').textContent='Comparing reports';
 $('results-info').textContent=`Viewing ${lastReport.type==='lost'?'lost':'found'} item: ${itemSummary(lastReport)}.`;
 const caption=document.querySelector('.candidate-heading p');
 if(caption)caption.textContent=`${ranked.length} possible ${ranked.length===1?'match':'matches'} for this ${lastReport.type} report.`;
 if(!ranked.length){
  grid.innerHTML=`<div class="empty"><div class="empty-icon">${icons('i-search')}</div><h2>No matches found yet</h2><p>Add a ${lastReport.type==='lost'?'found':'lost'} report in the same category or load example reports.</p><button class="btn ghost small" type="button" onclick="startReport('${lastReport.type==='lost'?'found':'lost'}')">Add report ${icons('i-arrow')}</button></div>`;
  return;
 }
 grid.innerHTML=ranked.map(({item,score},i)=>{
  const ico=categories.find(c=>c[0].toLowerCase()===String(item.category).toLowerCase())?.[1]||'i-tag';
  return `<article class="match-card"><div class="match-top"><span class="match-label">MATCH ${String(i+1).padStart(2,'0')}</span><strong class="score">${Math.round(score.total)}%</strong></div>
  <div class="match-main"><div class="match-icon">${icons(ico)}</div><div><h3 class="match-title">${safe(itemSummary(item))}</h3><div class="match-details"><strong>${safe(item.locations.join(' or '))}</strong><br>${safe(item.date)}<br>${safe(item.description.slice(0,180))}</div></div></div>
  <div class="score-bar"><span style="width:${Math.min(100,score.total)}%"></span></div></article>`;
 }).join('');
}
function renderReports(){let all=storage();refreshCount();if(!all.length){$('reports-area').innerHTML=`<div class="empty"><div class="empty-icon">${icons('i-tag')}</div><h2>No reports yet</h2><p>Reports you submit will appear here.</p><button class="btn primary" onclick="startReport('lost')">Report an item ${icons('i-arrow')}</button></div>`;return}$('reports-area').innerHTML=all.map(r=>`<article class="saved-report"><div class="saved-badge">${icons(categories.find(c=>c[0]===r.category)?.[1]||'i-tag')}</div><div class="grow"><div class="saved-title">${safe(r.color)} ${safe(r.category)}</div><div class="saved-meta">${safe(r.locations.join(' or '))} · ${safe(r.date)} · ${r.demo?'Example':r.type==='lost'?'Lost report':'Found report'}</div></div><div class="type">${r.type==='lost'?'LOST':'FOUND'}</div><button class="delete-report" onclick="viewMatch(${r.id})">Matches</button><button class="delete-report" onclick="deleteReport(${r.id})" aria-label="Remove ${safe(r.category)} report">Remove</button></article>`).join('')+`<div style="display:flex;justify-content:flex-end;gap:10px;flex-wrap:wrap;padding:12px 0"><button class="btn ghost small" onclick="loadSamples()">Load example reports</button><button class="btn primary small" onclick="startReport('lost')">New Report ${icons('i-plus')}</button></div>`}
function viewMatch(id){lastReport=storage().find(x=>x.id===id)||null;go('results')}
function deleteReport(id){if(!saveStorage(storage().filter(x=>x.id!==id)))return;if(lastReport?.id===id)lastReport=null;renderReports();toast('Report removed')}
function loadSamples(){const existing=storage();let now=Date.now();let samples=[
 {id:now-20,type:'lost',category:'Backpack',color:'Black',locations:['University Library'],date:'2026-11-20',brand:'',description:'black backpack with a front zipper and laptop pocket',privateFeatures:'small NASA sticker inside front pocket',demo:true},
 {id:now-19,type:'found',category:'Backpack',color:'Black',locations:['University Library'],date:'2026-11-20',brand:'',description:'black backpack with a front zipper and laptop pocket',privateFeatures:'small NASA sticker inside front pocket',demo:true},
 {id:now-18,type:'found',category:'Backpack',color:'Black',locations:['Sequoia Hall'],date:'2026-11-21',brand:'',description:'black backpack with a zipper and laptop pocket',privateFeatures:'small NASA sticker inside front pocket',demo:true},
 {id:now-17,type:'found',category:'Backpack',color:'Dark Blue',locations:['Bayramian Hall'],date:'2026-11-21',brand:'',description:'dark backpack with laptop pocket and front zipper',privateFeatures:'small sticker inside pocket',demo:true},
 {id:now-16,type:'lost',category:'Keys',color:'Silver',locations:['Sierra Hall','Manzanita Hall'],date:'2026-11-20',brand:'',description:'two silver keys on a ring with green tag',privateFeatures:'green tag with initial R',demo:true},
 {id:now-15,type:'found',category:'Keys',color:'Silver',locations:['Jerome Richfield Hall'],date:'2026-11-21',brand:'',description:'two silver keys on a ring with green tag',privateFeatures:'green tag with initial R',demo:true}
 ];samples=samples.filter(x=>!existing.some(r=>r.demo&&r.category===x.category&&r.type===x.type&&r.locations.join('|')===x.locations.join('|')));if(!samples.length){lastReport=existing.find(r=>r.demo&&r.type==='lost')||existing[0]||null;go('results');toast('Example reports already loaded');return}let all=[...samples,...existing];if(!saveStorage(all))return;lastReport=samples.find(r=>r.type==='lost')||all[0];refreshCount();go('results');toast('Example reports added')}
function parseCSV(data){
 const lines=[],row=[];let value='',quoted=false;
 for(let i=0;i<data.length;i++){
  const c=data[i];
  if(c==='"'){
   if(quoted&&data[i+1]==='"'){value+='"';i++}else quoted=!quoted;
  }else if(c===','&&!quoted){row.push(value);value='';}
  else if((c==='\n'||c==='\r')&&!quoted){
   if(c==='\r'&&data[i+1]==='\n')i++;
   row.push(value);if(row.some(x=>x.trim()))lines.push([...row]);row.length=0;value='';
  }else value+=c;
 }
 if(quoted)throw new Error('Unclosed quoted field');
 row.push(value);if(row.some(x=>x.trim()))lines.push([...row]);
 return lines;
}
function cleanDate(input){
 let s=String(input??'').trim();
 if(/^\d{8}$/.test(s))s=s.slice(0,4)+'-'+s.slice(4,6)+'-'+s.slice(6,8);
 if(!/^\d{4}-\d{2}-\d{2}$/.test(s))return null;
 const dt=new Date(s+'T12:00:00');
 if(!Number.isFinite(dt.getTime())||dt.getFullYear()!==+s.slice(0,4)||dt.getMonth()+1!==+s.slice(5,7)||dt.getDate()!==+s.slice(8,10))return null;
 return s;
}
async function importCsv(type,input){
 const file=input.files?.[0];if(!file)return;
 try{
  const rows=parseCSV(await file.text());
  if(!rows.length)throw new Error('Empty CSV');
  const headers=rows[0].map(x=>x.trim().toLowerCase().replace(/^\ufeff/,''));
  const required=['category','location','color','date','description'];
  if(required.some(h=>!headers.includes(h)))throw new Error('CSV needs category, location, color, date, and description headers');
  const col=(row,name)=>(row[headers.indexOf(name)]??'').trim();
  let current=Date.now();const records=[];let skipped=0;
  for(let i=1;i<rows.length;i++){
   const row=rows[i],category=col(row,'category'),color=col(row,'color'),description=col(row,'description'),date=cleanDate(col(row,'date'));
   const locations=col(row,'location').split('|').map(x=>x.trim()).filter(Boolean).slice(0,type==='lost'?2:1);
   if(!category||!description||!date||!locations.length){skipped++;continue}
   records.push({id:current+i,type,category,color,locations,date,brand:col(row,'brand'),description,privateFeatures:col(row,'uf')||col(row,'unique features'),createdAt:new Date().toISOString(),imported:true});
  }
  if(!records.length)throw new Error('No valid reports in file');
  saveStorage([...records,...storage()]);lastReport=records[0];refreshCount();go('results');
  toast(`${records.length} ${type} ${records.length===1?'report':'reports'} added${skipped?`, ${skipped} skipped`:''}`);
 }catch(e){toast(`Could not import CSV: ${e.message}`)}
 finally{input.value=''}
}
function toast(msg){const el=$('toast');el.textContent=msg;el.classList.add('visible');clearTimeout(toast.timer);toast.timer=setTimeout(()=>el.classList.remove('visible'),2700)}
refreshCount();document.body.classList.add('on-home');
