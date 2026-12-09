let state, catalog, skill='mining', page='profile', openWindow=null, logFilter='all', busy=false, syncedAt=0, toastTimer, pendingConfirmation=null;
const $=selector=>document.querySelector(selector);
const esc=value=>String(value).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const title=s=>s.charAt(0).toUpperCase()+s.slice(1);
const number=n=>Number(n).toLocaleString();
const compact=n=>n>=10000?`${Math.floor(n/1000)}k`:n>=1000?`${(n/1000).toFixed(1).replace(/\.0$/,'')}k`:String(n);

// Proposed place names for the prototype's skill locations (not confirmed canon).
const PLACES={mining:'Copper Hills',woodcutting:'Willow Brook',fishing:'Millpond',herbalism:'Dewmint Glade',cooking:'Hearth Kitchen',alchemy:'Stillwater Hut',crafting:"Mara's Forge",enhancing:"Mara's Forge",starweaving:"Stargazer's Knoll"};
const TRAVEL=['mining','woodcutting','fishing','herbalism','cooking','alchemy','crafting','starweaving'];
const WINDOWS={inventory:'Inventory & equipment',workshop:'The village workshop',quests:'Quest log',journal:'Journal',dev:'Prototype testing tools'};
const HOTKEY_WINDOWS={b:'inventory',k:'workshop',l:'quests',j:'journal'};

const paths={mining:'M5 8Q14 1 25 9M17 5L8 27M7 26L10 28',woodcutting:'M17 4L7 28M14 6L23 7L27 17L13 15Z',fishing:'M8 5L24 27M9 6Q25 3 24 15Q23 21 19 18',herbalism:'M16 28V8M16 18Q2 18 5 7Q16 7 16 18M16 23Q29 23 27 12Q17 12 16 23',crafting:'M6 9L16 4L26 9L16 15ZM6 9V22L16 28L26 22V9M16 15V28',enhancing:'M16 3L27 15L16 29L5 15ZM5 15H27M16 3L11 15L16 29L21 15Z',cooking:'M6 14H26L23 26H9ZM10 4Q6 8 11 11M18 3Q14 7 19 10',alchemy:'M12 3H20M14 3V13L6 25Q5 29 10 29H23Q28 29 26 25L18 13V3M10 21H23',combat:'M6 27L25 5L26 3L23 4L4 25M9 19L15 25',starweaving:'M16 3L19 12L28 12L21 18L24 27L16 22L8 27L11 18L4 12L13 12Z'};
function icon(type){return `<svg viewBox="0 0 32 32" aria-hidden="true"><path d="${paths[type]||paths.crafting}" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>`}
const familyArt={
  ore:'<path d="M8 21l6-11 10 4-4 10Z" fill="#b8763f" stroke="#e8ad78" stroke-width="1.5"/>',
  bar:'<path d="M6 21l4-8h14l-4 8Z" fill="#c08a52" stroke="#eab884" stroke-width="1.5"/>',
  wood:'<rect x="6" y="12" width="20" height="9" rx="4" fill="#8a6a42" stroke="#c9a070" stroke-width="1.5"/><circle cx="23" cy="16.5" r="2.5" fill="#d8b888"/>',
  herb:'<path d="M16 27V12M16 18Q6 18 8 9Q16 9 16 18M16 22Q26 22 24 13Q17 13 16 22" fill="#5f9a55" stroke="#9fd08a" stroke-width="1.3"/>',
  fish:'<path d="M5 16Q14 7 23 16Q14 25 5 16ZM23 16L28 11V21Z" fill="#7fa8c0" stroke="#bfe0ee" stroke-width="1.3"/>',
  gem:'<path d="M16 5l7 9-7 13-7-13Z" fill="#cfe4f2" stroke="#8fb8d8" stroke-width="1.5"/>',
  food:'<path d="M6 15H26L23 25H9Z" fill="#a8774a" stroke="#e0b07a" stroke-width="1.5"/><path d="M12 6Q9 9 12 12M18 5Q15 8 18 11" stroke="#d8d0c0" stroke-width="1.3" fill="none"/>',
  potion:'<path d="M13 5H19V12L24 22Q25 27 20 27H12Q7 27 8 22L13 12Z" fill="#6aa88a" stroke="#a8e0c4" stroke-width="1.5"/>',
  craft_practice:'<path d="M8 11L16 7L24 11L16 15ZM8 11V21L16 25L24 21V11" fill="#6c5a3e" stroke="#d4b778" stroke-width="1.4"/>',
  enhance_practice:'<path d="M16 5L25 15L16 27L7 15Z" fill="#4e6a5a" stroke="#a9c98f" stroke-width="1.4"/>'};
function itemIcon(id){const fam=catalog.resources[id]?.family;if(fam&&familyArt[fam])return `<svg viewBox="0 0 32 32" aria-hidden="true">${familyArt[fam]}</svg>`;return icon(catalog.gear[id]?'combat':'crafting')}
function itemName(id){return catalog.resources[id]?.name||catalog.gear[id]?.name||id}
function qty(id){return state.inventory[id]||0}
function skillState(id){return state.skills.find(s=>s.id===id)}
function progressOf(s){return s.next?100*(s.xp-s.floor)/(s.next-s.floor):100}
function duration(sec){sec=Math.max(0,Math.floor(sec));const h=Math.floor(sec/3600),m=Math.floor(sec%3600/60),s=sec%60;return h?`${h}h ${m}m`:`${m}m ${String(s).padStart(2,'0')}s`}
function clock(at){return new Date(at*1000).toLocaleTimeString([],{hour:'2-digit',minute:'2-digit'})}
function enhanceChance(){return Math.round((.55+.4*(skillState('enhancing').level-1)/149)*100)}
function enhanceCost(t){return {id:t.enhancement_material||'gem_01',n:t.enhancement_material_quantity||1}}
function toast(text){if(!text)return;clearTimeout(toastTimer);$('#toast').textContent=text;$('#toast').hidden=false;toastTimer=setTimeout(()=>$('#toast').hidden=true,5000)}
function error(text){$('#error').textContent=text;$('#error').hidden=!text}
async function json(url,options){const response=await fetch(url,options);const data=await response.json();if(!response.ok)throw new Error(data.error||'Could not reach your save.');return data}
function setConnection(ok){const c=$('#connection');c.textContent=ok?'● Saved on this computer':'● Connection interrupted';c.classList.toggle('offline',!ok)}
function receive(data){state={bonuses:[],constellations:{},...data};syncedAt=performance.now();setConnection(true);render()}
async function sync(){if(!catalog||busy||document.hidden)return;try{receive(await json('/api/state'));error('')}catch(e){setConnection(false);error('Your server is unavailable. Saved actions will resume when it reconnects.')}}
function askConfirmation(text,action){pendingConfirmation=action;$('#confirm-text').textContent=text;$('#confirm-dialog').showModal()}
$('#confirm-cancel').addEventListener('click',()=>{$('#confirm-dialog').close();pendingConfirmation=null});
$('#confirm-accept').addEventListener('click',()=>{const action=pendingConfirmation;pendingConfirmation=null;$('#confirm-dialog').close();action?.()});
$('#confirm-dialog').addEventListener('cancel',()=>{pendingConfirmation=null});
async function command(operation,payload={}){
  if(busy)return;busy=true;document.body.classList.add('busy');error('');
  const body=JSON.stringify({operation,payload,request_id:crypto.randomUUID()});
  try{
    let result;
    // Reuse the operation ID when retrying a lost response.
    for(let attempt=0;attempt<2;attempt++){
      try{result=await json('/api/action',{method:'POST',headers:{'Content-Type':'application/json','X-Prototype-Request':'1'},body});break}
      catch(e){if(attempt===0 && e instanceof TypeError)continue;throw e}
    }
    receive(result);toast(result.message);
  }catch(e){error(e.message);try{receive(await json('/api/state'))}catch{}}
  finally{busy=false;document.body.classList.remove('busy')}
}

function render(){
  $('#gold').textContent=number(state.gold);
  $('#total-level').textContent=`Total level ${state.skills.reduce((t,s)=>t+s.level,0)} · ${state.skills.length} skills`;
  document.querySelectorAll('.menu [data-window]').forEach(b=>b.setAttribute('aria-pressed',String(openWindow===b.dataset.window)));
  document.querySelectorAll('[data-page]').forEach(b=>b.setAttribute('aria-pressed',String(page===b.dataset.page&&!openWindow)));
  $('.center').classList.toggle('profile-mode',page==='profile');
  $('#profile-page').hidden=page!=='profile';
  $('#dev-button').hidden=!state.dev_tools;
  renderSkills();renderTravel();renderSkillPanel();renderLog();renderQuest();renderProfile();renderActivity();renderHotkeys();renderXp();renderWindow();
}
const running=id=>state.action?.rule.skill===id;
function renderSkills(){
  $('#skill-nav').innerHTML=[...state.skills].sort((a,b)=>(a.id==='combat')-(b.id==='combat')).map(s=>{
    if(s.id==='combat')return `<button class="skill-row" disabled title="Combat is planned for the next slice">${icon('combat')}<span class="grow"><span class="line">Combat<span class="lv">next slice</span></span></span></button>`;
    return `<button class="skill-row ${page==='explore'&&skill===s.id?'selected':''}" data-skill="${s.id}" aria-current="${page==='explore'&&skill===s.id}">${icon(s.id)}<span class="grow"><span class="line">${title(s.id)}<span class="lv ${running(s.id)?'running':''}">${running(s.id)?'● ':''}${s.level}</span></span><span class="bar ${running(s.id)?'green':''}"><span style="width:${progressOf(s)}%"></span></span></span></button>`}).join('');
}
function renderTravel(){
  $('#travel').innerHTML=TRAVEL.map(id=>{const label=id==='crafting'?`${PLACES[id]} · Crafting & Enhancing`:`${PLACES[id]} · ${title(id)}`;const on=running(id)||(id==='crafting'&&running('enhancing'));return `<button data-skill="${id}" class="${on?'running':''} ${skill===id?'selected':''}">${on?'● ':''}${esc(label)}</button>`}).join('');
}
const EFFECT_LABEL={speed:'speed',xp:'XP',yield:'yield'};
const star=id=>catalog.constellations.find(c=>c.id===id);
function starRank(c){return Math.min(c.ranks,Math.floor((state.constellations[c.id]||0)/c.cycles_per_rank))}
function bonusText(skillId){const list=state.bonuses.filter(b=>b.skill===skillId);return list.length?list.map(b=>`${EFFECT_LABEL[b.effect]} +${b.percent}%`).join(' · '):''}
function actionInputs(a){return Object.entries(a.inputs).map(([id,n])=>`<span class="${qty(id)<n?'missing':''}">${n} × ${esc(itemName(id))} (have ${number(qty(id))})</span>`).join(', ')}
function renderSkillPanel(){
  const s=skillState(skill),actions=catalog.actions.filter(a=>a.skill===skill);
  const rows=actions.map(a=>{
    const locked=s.level<a.level,active=state.action?.rule.id===a.id,available=Object.entries(a.inputs).every(([id,n])=>qty(id)>=n);
    const c=a.constellation&&star(a.constellation);
    const where=c?`${title(c.target_skill)} ${EFFECT_LABEL[c.effect]} +${c.per_rank_percent}% per rank · Rank ${starRank(c)} / ${c.ranks}${starRank(c)<c.ranks?` (${number((state.constellations[c.id]||0)%c.cycles_per_rank)} / ${number(c.cycles_per_rank)} cycles)`:' · fully charted'}`:Object.keys(a.inputs).length?`Uses ${actionInputs(a)}`:esc(PLACES[skill]||'Hearthmeadow');
    const control=active?'<span class="running-tag">● Working</span>':`<button class="primary" data-start="${a.id}" ${locked||!available?'disabled':''}>${locked?'Unlocks at Lv '+a.level:!available?'Needs materials':esc(a.verb)}</button>`;
    return `<div class="action-row ${locked?'locked':''} ${active?'running':''}"><div class="slot big">${a.output?itemIcon(a.output):icon(skill)}</div><div class="info"><div class="name">${esc(a.name)}</div><div class="sub">Lv ${a.level} · ${a.seconds}s · +${a.xp} XP · ${where}</div></div>${control}</div>`}).join('');
  const bonus=bonusText(skill);
  const note=skill==='starweaving'?`<div class="skill-note"><span>Studying a constellation charts its stars. Each rank is a permanent bonus to another idle skill (max ${catalog.bonus_cap}% per skill and effect). New ranks apply the next time you start that skill.</span></div>${state.bonuses.length?`<div class="skill-note"><span>Your celestial bonuses: ${state.bonuses.map(b=>`${title(b.skill)} ${EFFECT_LABEL[b.effect]} +${b.percent}%`).join(' · ')}</span></div>`:''}`:skill==='crafting'||skill==='enhancing'?`<div class="skill-note"><span>Making and enhancing equipment is instant at the workshop and gives no XP. Practise here to level up.</span><button class="quiet" data-window="workshop">Open workshop (K)</button></div>`:'';
  $('#skill-panel').innerHTML=`<div class="skill-head"><h2>${title(skill)}</h2><span class="level-tag">LEVEL ${s.level} / 150</span></div><div class="progress"><div style="width:${progressOf(s)}%"></div></div><div class="meta"><span>${number(s.xp)} XP${bonus&&skill!=='starweaving'?` · <span class="celestial">✦ Celestial bonus: ${bonus}</span>`:''}</span><span>${s.next?number(s.next-s.xp)+' XP to level '+(s.level+1):'Mastered'}</span></div><div class="action-grid">${rows||'<p class="muted">No activities for this skill in the prototype yet.</p>'}</div>${note}`;
}
function logKind(m){if(/fail/i.test(m))return 'fail';if(/Mara|Chapter|quest|map/i.test(m))return 'quest';if(/Crafted|gave you|succeeded|Equipped/i.test(m))return 'loot';return 'system'}
function renderLog(){
  document.querySelectorAll('#log-tabs [data-log]').forEach(b=>b.setAttribute('aria-selected',String(b.dataset.log===logFilter)));
  const lines=state.history.map(h=>({...h,kind:logKind(h.message)})).filter(h=>logFilter==='all'||h.kind===logFilter||(logFilter==='system'&&h.kind==='fail'));
  $('#history').innerHTML=lines.length?lines.map(h=>`<div class="log-line kind-${h.kind}"><time>${clock(h.at)}</time>${esc(h.message)}</div>`).join(''):'<p class="muted">Nothing here yet. Choose a skill to start your journey.</p>';
}
function questInfo(){
  const step=state.quest,swordReady=state.equipment.some(e=>e.template==='gear_sword_01');
  if(step===0)return {step,ready:qty('ore_01')>=6&&qty('wood_01')>=4,objectives:[{text:'Deliver Copper Ore',have:Math.min(6,qty('ore_01')),need:6},{text:'Deliver Willow Logs',have:Math.min(4,qty('wood_01')),need:4}],quote:'“A little copper, a little willow. Every good blade begins with a walk.”',reward:'50 gold, 3 Quartz',button:'Deliver materials'};
  if(step===1)return {step,ready:swordReady,objectives:[{text:'Craft a Copper Sword',have:swordReady?1:0,need:1}],quote:'“There’s a mark in this ore. Make a blade, and see what the fire reveals.”',reward:'100 gold · keep your blade',button:'Show Mara your blade'};
  return {step,ready:false,objectives:[],quote:'“That isn’t a scratch. It’s the old well. Why would anyone hide a map in copper?”',reward:'',button:''};
}
function objectivesHtml(q){return q.objectives.map(o=>`<div class="objective ${o.have>=o.need?'done':''}"><span>${o.have>=o.need?'✓':'▸'} ${esc(o.text)}</span><span>${o.have} / ${o.need}</span></div>`).join('')+(q.ready?'<div class="objective next"><span>▸ Return to Mara at the forge</span></div>':'')}
function renderQuest(){
  const q=questInfo(),done=q.step===2;
  $('#quest').innerHTML=`<div class="panel-head"><span class="kicker">${done?'QUESTS':'QUESTS · 1 ACTIVE'}</span><button class="small-head-button" data-window="quests">Quest log <kbd>L</kbd></button></div><div class="quest-card ${q.ready?'ready':''}"><div class="npc"><div class="portrait small" aria-hidden="true">M</div><div><div class="quest-type">STORY · CHAPTER I${done?' · COMPLETE':q.ready?' · READY':''}</div><div class="quest-title">A mark beneath the copper</div></div></div>${done?`<p class="quote">${q.quote}</p><div class="reward">The next chapter is still being written.</div><button class="quiet" data-window="journal">Read in journal (J)</button>`:`${objectivesHtml(q)}<button class="primary" data-quest ${q.ready?'':'disabled'}>${q.button} · ${q.reward}</button>`}</div>`;
}
function inventoryHtml(){
  const items=Object.entries(state.inventory).filter(([,n])=>n>0);
  return `<div class="section-heading"><h3>Satchel</h3><span class="muted">${items.length} resource types</span></div><div class="inventory-grid">${items.map(([id,n])=>`<div class="inventory-item"><div class="slot">${itemIcon(id)}</div><span>${esc(itemName(id))}</span><strong>${number(n)}</strong></div>`).join('')||'<p class="muted">Your satchel is empty. Gather resources to begin.</p>'}</div>`;
}
const PRIMARY_ATTRIBUTES=[['Strength','Physical Damage','Armor Penetration'],['Agility','Attack Speed','Evasion'],['Intelligence','Magic Damage','Magic Penetration'],['Vitality','Maximum HP','Defense'],['Dexterity','Accuracy','Critical Chance'],['Luck','Critical Damage','Special effects'],['Wisdom','Magic Resistance','Critical Resistance']];
const COMBAT_SECONDARIES=[['Offense','Attack · Physical Damage · Magic Damage · Boss Damage · Critical Chance · Critical Damage · Attack Speed · Accuracy · Armor Penetration · Magic Penetration · Lifesteal'],['Defense','Maximum HP · Defense · Magic Resistance · Evasion · Damage Reduction · Critical Resistance'],['Utility','Cooldown Reduction · Movement Speed']];
function plannedCombatSheet(){return `<section class="panel profile-stat-panel combat-sheet"><div class="section-heading"><div><span class="kicker">COMBAT DESIGN PREVIEW</span><h2>Attributes & stats</h2></div><span class="planned-tag">PLANNED</span></div><p class="muted">The combat engine will derive these values from attributes, equipment, accessories and passives. Allocation and formulas are not active yet.</p><div class="attribute-grid">${PRIMARY_ATTRIBUTES.map(([name,a,b])=>`<div class="attribute-card"><strong>${name}</strong><span>${a}</span><span>${b}</span></div>`).join('')}</div><div class="secondary-groups">${COMBAT_SECONDARIES.map(([name,stats])=>`<div><span class="kicker">${name.toUpperCase()}</span><p>${stats}</p></div>`).join('')}</div><a class="link-button" href="/docs/COMBAT_STATS.md" target="_blank" rel="noreferrer">Read combat stat contract →</a></section>`}
function renderProfile(){
  const total=state.skills.reduce((t,s)=>t+s.level,0), xp=state.skills.reduce((t,s)=>t+s.xp,0);
  const weapon=state.equipment.find(e=>e.id===state.equipped);
  const ranks=catalog.constellations.reduce((t,c)=>t+starRank(c),0);
  $('#profile-page').innerHTML=`<section class="profile-hero"><div class="profile-identity"><div class="profile-sigil" aria-hidden="true">W</div><div><div class="eyebrow">YOUR ADVENTURE</div><h1>Wanderer</h1><p>Hearthmeadow · The Verdant Reach</p><span class="profile-status">${state.action?'● '+esc(title(state.action.rule.skill))+' in progress':'○ Resting in the village'}</span></div></div><div class="hero-caption">Every quiet moment,<br>a little further.</div></section>
  <div class="profile-totals"><div><span class="kicker">TOTAL SKILL LEVEL</span><strong>${number(total)} <small>/ ${state.skills.length*150}</small></strong></div><div><span class="kicker">TOTAL EXPERIENCE</span><strong>${number(xp)} <small>XP</small></strong></div><div><span class="kicker">SKILLS MASTERED</span><strong>${state.skills.filter(s=>s.level===150).length} <small>/ ${state.skills.length}</small></strong></div></div>
  <section class="panel profile-skills"><div class="section-heading"><div><span class="kicker">CHARACTER PROGRESSION</span><h2>Your skills</h2></div><span class="muted">Each skill · level 1–150</span></div><div class="profile-skill-grid">${[...state.skills].sort((a,b)=>(a.id==='combat')-(b.id==='combat')).map(s=>`<button class="profile-skill ${running(s.id)?'is-running':''}" data-skill="${s.id}" ${s.id==='combat'?'disabled':''}><span class="profile-skill-icon">${icon(s.id)}</span><span class="grow"><span class="skill-card-heading"><strong>${title(s.id)}</strong><span>${s.level}<small> / 150</small></span></span><span class="bar"><span style="width:${progressOf(s)}%"></span></span><span class="skill-card-caption">${s.id==='combat'?'Combat gameplay coming later':running(s.id)?'● Training · '+number(s.xp)+' XP':s.next?number(s.next-s.xp)+' XP to next level':'Mastered'}</span></span></button>`).join('')}</div></section>
  <div class="profile-details"><section class="panel profile-stat-panel"><span class="kicker">CURRENT COMBAT</span><h2>Battle readiness</h2><dl><div><dt>Combat level</dt><dd>${skillState('combat').level}</dd></div><div><dt>Weapon attack</dt><dd>${weapon?weapon.stat:'—'}</dd></div></dl><p class="muted">Combat encounters are coming in a later slice.</p></section><section class="panel profile-stat-panel"><span class="kicker">STARWEAVING</span><h2>Celestial blessings</h2><div class="rank-total">${ranks} <span class="muted">constellation ranks earned</span></div>${state.bonuses.length?`<ul class="bonus-list">${state.bonuses.map(b=>`<li>${esc(title(b.skill))}<span>+${b.percent}% ${EFFECT_LABEL[b.effect]}</span></li>`).join('')}</ul>`:'<p class="muted">Study the stars to earn permanent skill bonuses.</p>'}<button class="link-button" data-skill="starweaving">Visit Stargazer’s Knoll →</button></section></div>${plannedCombatSheet()}`;
  $('#adventure-summary').innerHTML=`<span class="kicker">YOUR JOURNEY</span><h2>Small beginnings</h2><p class="muted">A quiet village. A strange mark in the copper. A story waiting to unfold.</p><div class="journey-detail"><span>Chapter I</span><span>${state.quest===2?'Complete':state.quest===1?'At the forge':'Gathering clues'}</span></div><button class="quiet" data-window="journal">Open your journal <kbd>J</kbd></button><div class="idle-reminder"><span class="kicker">AT YOUR OWN PACE</span><p>One activity continues for up to eight hours. Return whenever you’re ready to begin again.</p></div>`;
}
function gearLine(e){const t=catalog.gear[e.template];return `<div class="gear-line"><div class="slot big">${icon('combat')}</div><div class="info"><div class="gear-name">${esc(t.name)}</div><div class="muted">${e.stat} / ${e.cap} attack · ${e.attempts} attempts left</div></div></div>`}
function enhanceButton(e){const t=catalog.gear[e.template],c=enhanceCost(t);return `<button class="primary" data-enhance="${e.id}" ${!e.attempts||e.stat>=e.cap||qty(c.id)<c.n?'disabled':''}>Enhance · ${c.n} ${esc(itemName(c.id))} · ${enhanceChance()}%</button>`}
function renderActivity(){
  const a=state.action;
  if(!a){$('#activity').innerHTML=`<div class="activity-top"><span class="activity-label idle">RESTING</span></div><div class="progress"><div style="width:0"></div></div><div class="meta"><span>${state.last_action?esc(state.last_action.name+' · '+state.last_action.reason):'Choose a skill. Your character keeps working while you are away.'}</span></div>`;return}
  $('#activity').innerHTML=`<div class="activity-top"><span class="activity-label">● ${esc(a.rule.skill.toUpperCase())} · ${esc(a.rule.name.toUpperCase())}</span><button class="quiet" data-stop>Stop</button></div><div class="progress green"><div id="cycle-bar"></div></div><div class="meta"><span><span id="cycle-label"></span> · ${number(a.credited)} saved · +${a.rule.xp} XP</span><span id="remaining"></span></div>`;tick();
}
function tick(){if(!state?.action)return;const a=state.action,now=state.now+(performance.now()-syncedAt)/1000,end=Math.min(now,a.deadline);const phase=Math.max(0,(end-a.started)%a.rule.seconds);if($('#cycle-bar'))$('#cycle-bar').style.width=`${now>=a.deadline?100:phase/a.rule.seconds*100}%`;if($('#cycle-label'))$('#cycle-label').textContent=now>=a.deadline?'Session finished, syncing':`Next cycle in ${Math.ceil(a.rule.seconds-phase)}s`;if($('#remaining'))$('#remaining').textContent=`${duration(a.deadline-now)} left of 8h`}
const hotkeySkills=()=>state.skills.filter(s=>s.id!=='combat');
function renderHotkeys(){
  $('#hotkeys').innerHTML=hotkeySkills().map((s,i)=>`<button class="hk ${page==='explore'&&skill===s.id?'selected':''} ${running(s.id)?'running':''}" data-skill="${s.id}" aria-label="${title(s.id)}, level ${s.level}, hotkey ${i+1}" title="${title(s.id)} (${i+1})"><i>${i+1}</i>${icon(s.id)}<b>${s.level}</b></button>`).join('');
}
function renderXp(){
  const s=skillState(state.action?.rule.skill||skill);
  $('#xp').innerHTML=`<div class="meta"><span>${title(s.id)} ${s.level}</span><span>${s.next?`${number(s.xp)} / ${number(s.next)} XP`:'Mastered'}</span></div><div class="progress"><div style="width:${progressOf(s)}%"></div></div><div class="note">One activity · up to 8 hours offline</div>`;
}

function windowBody(name){
  if(name==='workshop')return `<p class="muted">Crafting is instant and gives no XP. Train Crafting and Enhancing separately to improve your rolls.</p>`+catalog.recipes.map(r=>{const can=r.inputs.every(i=>qty(i.item_id)>=i.quantity),gear=catalog.gear[r.output_id],locked=skillState(r.skill).level<r.required_level;return `<div class="list-row"><div class="slot big">${itemIcon(r.output_id)}</div><div class="info"><h3>${esc(itemName(r.output_id))}</h3><div class="sub">${r.inputs.map(i=>`<span class="${qty(i.item_id)<i.quantity?'missing':''}">${i.quantity} × ${esc(itemName(i.item_id))} (have ${number(qty(i.item_id))})</span>`).join(', ')}</div><div class="sub">${gear?`${gear.initial_min}–${gear.initial_max} base attack · cap ${gear.absolute_cap} · ${gear.enhancement_attempts} enhancement attempts`:`${title(r.skill)} Lv ${r.required_level} · instant`}</div></div><button class="primary" data-craft="${r.id}" ${can&&!locked?'':'disabled'}>${locked?'Lv '+r.required_level:'Craft one'}</button></div>`}).join('');
  if(name==='inventory')return inventoryHtml()+`<div class="section-heading"><h3>Equipment</h3><button class="quiet" data-window="workshop">Open workshop (K)</button></div>`+(state.equipment.map(e=>`<div class="list-row"><div class="info">${gearLine(e)}<div class="sub" style="margin-top:6px">${state.equipped===e.id?'Equipped. ':''}Failure uses an attempt. Equipment is never destroyed.</div></div><div class="row-actions"><button class="quiet" data-equip="${e.id}" ${state.equipped===e.id?'disabled':''}>${state.equipped===e.id?'Equipped':'Equip'}</button>${enhanceButton(e)}</div></div>`).join('')||'<div class="empty">No weapons yet. Craft a Copper Sword at the workshop.</div>');
  if(name==='quests'){const q=questInfo(),done=q.step===2;return `<div class="list-row" style="align-items:flex-start"><div class="portrait" aria-hidden="true">M</div><div class="info"><div class="quest-type">STORY · CHAPTER I · SMALL BEGINNINGS ${done?'· COMPLETE':q.ready?'· READY TO TURN IN':''}</div><h3>A mark beneath the copper</h3><div class="sub">Mara · The village smith · Mara's Forge</div><p class="quote" style="margin-top:8px">${q.quote}</p></div></div><div class="columns"><div><div class="kicker">REQUIRES</div><div class="sub muted">Nothing. This is where your story begins.</div></div><div><div class="kicker">UNLOCKS</div><div class="sub muted">The next chapter is still being written.</div></div></div>${done?'<div class="empty">Chapter complete. Read it again any time in the journal.</div>':`<div><div class="kicker">OBJECTIVES</div>${objectivesHtml(q)}</div><div class="reward">REWARD · ${q.reward}</div><button class="primary" data-quest ${q.ready?'':'disabled'}>${q.button}</button>`}`}
  if(name==='journal')return `<article class="chapter"><div class="kicker">CHAPTER I</div><h3 style="font-size:22px;margin:6px 0 12px">A mark beneath the copper</h3><p>You arrived with an empty satchel and no particular destination. Mara, the village smith, offered a little work: copper from the hillside and willow from the brook.</p><p>“The old well has been humming again,” she said, almost to herself. “Probably the wind. Bring me those materials, and we’ll make something useful.”</p>${state.quest>=1?'<p>The copper carries a tiny branching mark. Mara lays three pieces of quartz beside it. The crystals answer with a faint warmth. “Forge a blade,” she says. “Let’s see if the mark survives the fire.”</p>':''}${state.quest>=2?'<p>The mark survives. It is no scratch: it is a map. A single line runs from the edge of your blade toward a circle beneath the old well.</p><p><strong>End of the prototype chapter.</strong> Your progress is saved. The next chapter has not been built yet.</p>':''}</article>`;
  if(name==='dev')return `<p class="muted">Advance this demo save’s clock to test offline progress. This is not a gameplay benefit.</p><div class="dev-buttons"><button class="quiet" data-advance="60">+1 minute</button><button class="quiet" data-advance="3600">+1 hour</button><button class="quiet" data-advance="28800">+8 hours</button></div>`;
  return '';
}
function renderWindow(){
  const w=$('#window');
  if(!openWindow||(openWindow==='dev'&&!state.dev_tools)){w.hidden=true;return}
  $('#window-title').textContent=WINDOWS[openWindow];$('#window-body').innerHTML=windowBody(openWindow);w.hidden=false;
}
function toggleWindow(name){openWindow=openWindow===name?null:name;render();if(openWindow)$('#window .close').focus()}
function selectPage(id){page=id;openWindow=null;render()}
function selectSkill(id){if(id==='combat')return;skill=id;page='explore';openWindow=null;render()}

document.addEventListener('click',e=>{
  const b=e.target.closest('button');if(!b||b.disabled||busy)return;
  if(b.hasAttribute('data-close')){openWindow=null;render();return}
  if(b.dataset.page){selectPage(b.dataset.page);return}
  if(b.dataset.window){toggleWindow(b.dataset.window);return}
  if(b.dataset.log){logFilter=b.dataset.log;renderLog();return}
  if(b.dataset.skill){selectSkill(b.dataset.skill);return}
  if(b.dataset.start){const payload={action:b.dataset.start,expected_action:state.action?.id||null};if(state.action){askConfirmation('Switch activities? Completed cycles are saved; the unfinished cycle is discarded.',()=>command('start',payload));return}command('start',payload)}
  if(b.hasAttribute('data-stop'))command('stop',{expected_action:state.action?.id||null});
  if(b.dataset.craft)command('craft',{recipe:b.dataset.craft});
  if(b.dataset.equip)command('equip',{item:b.dataset.equip});
  if(b.dataset.enhance){const item=state.equipment.find(x=>x.id===b.dataset.enhance),c=enhanceCost(catalog.gear[item.template]);askConfirmation(`Use ${c.n} ${itemName(c.id)} and one enhancement attempt? Failure also uses the attempt. Your equipment will not be destroyed.`,()=>command('enhance',{item:b.dataset.enhance}))}
  if(b.hasAttribute('data-quest'))command('quest');
  if(b.dataset.advance)command('advance',{seconds:Number(b.dataset.advance)});
});
document.addEventListener('keydown',e=>{
  if(!state||e.metaKey||e.ctrlKey||e.altKey||$('#confirm-dialog').open)return;
  if(e.target.closest('input,textarea,select,[contenteditable]'))return;
  if(e.key==='Escape'&&openWindow){openWindow=null;render();return}
  const key=e.key.toLowerCase();
  if(key==='c'||key==='m'){e.preventDefault();selectPage(key==='c'?'profile':'explore');return}
  if(HOTKEY_WINDOWS[key]){e.preventDefault();toggleWindow(HOTKEY_WINDOWS[key]);return}
  const n=Number(e.key);if(n>=1&&n<=hotkeySkills().length){selectSkill(hotkeySkills()[n-1].id)}
});
async function boot(){try{catalog={constellations:[],bonus_cap:25,...await json('/api/catalogue')};const data=await json('/api/state');if(data.action)skill=data.action.rule.skill;receive(data);const gained=Object.entries(data.gained);if(gained.length)toast('Welcome back. Saved '+gained.map(([id,n])=>`${number(n)} ${itemName(id)}`).join(', ')+'.')}catch(e){setConnection(false);error('Could not load your adventure. Make sure the local server is running, then refresh.')}}
setInterval(tick,250);setInterval(sync,8000);document.addEventListener('visibilitychange',()=>{if(!document.hidden&&catalog)sync()});boot();
