// Combat-first client. The previous skilling HUD is kept in prototype/legacy_ui_docked_v0.2/.
let state, catalog, selected=null, style='physical', food, openWindow=null, logTab='battle', busy=false, syncedAt=0, toastTimer, pendingConfirmation=null;
let arenaKey=null, shownEvents=0, syncRequested=new Set();
const $=selector=>document.querySelector(selector);
const esc=value=>String(value).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const title=s=>s.charAt(0).toUpperCase()+s.slice(1);
const number=n=>Number(n).toLocaleString();
function duration(sec){sec=Math.max(0,Math.floor(sec));const h=Math.floor(sec/3600),m=Math.floor(sec%3600/60),s=sec%60;return h?`${h}h ${m}m`:`${m}m ${String(s).padStart(2,'0')}s`}
function clock(at){return new Date(at*1000).toLocaleTimeString([],{hour:'2-digit',minute:'2-digit'})}
function toast(text){if(!text)return;clearTimeout(toastTimer);$('#toast').textContent=text;$('#toast').hidden=false;toastTimer=setTimeout(()=>$('#toast').hidden=true,5000)}
function error(text){$('#error').textContent=text;$('#error').hidden=!text}
async function json(url,options){const response=await fetch(url,options);const data=await response.json();if(!response.ok)throw new Error(data.error||'Could not reach your save.');return data}
function setConnection(ok){const c=$('#connection');c.textContent=ok?'● Saved on this computer':'● Connection interrupted';c.classList.toggle('offline',!ok)}
function askConfirmation(text,action){pendingConfirmation=action;$('#confirm-text').textContent=text;$('#confirm-dialog').showModal()}
$('#confirm-cancel').addEventListener('click',()=>{$('#confirm-dialog').close();pendingConfirmation=null});
$('#confirm-accept').addEventListener('click',()=>{const action=pendingConfirmation;pendingConfirmation=null;$('#confirm-dialog').close();action?.()});
$('#confirm-dialog').addEventListener('cancel',()=>{pendingConfirmation=null});

const itemName=id=>catalog.resources[id]?.name||catalog.gear[id]?.name||id;
const qty=id=>state.inventory[id]||0;
const combatSkill=()=>state.skills.find(s=>s.id==='combat');
const monsterById=id=>catalog.monsters.find(m=>m.id===id);
const hunting=()=>state.action?.rule.monster?state.action:null;
const serverNow=()=>state.now+(performance.now()-syncedAt)/1000;
const pct=v=>`${Number(v.toFixed(2))}%`;
const foods=()=>Object.keys(catalog.foods).filter(id=>qty(id)>0);
const chosenFood=()=>food===undefined?(foods()[0]||null):food;

const gainedText=g=>Object.entries(g).map(([id,n])=>id==='gold'?`${number(n)} gold`:`${number(n)} ${itemName(id)}`).join(', ');
function receive(data){state=data;syncedAt=performance.now();setConnection(true);if(!selected)selected=hunting()?.rule.monster||catalog.monsters[0].id;render()}
async function sync(){if(!catalog||busy||document.hidden)return;try{receive(await json('/api/state'));error('')}catch(e){setConnection(false);error('Your server is unavailable. Your hunt continues and will settle when it reconnects.')}}
async function command(operation,payload={}){
  if(busy)return;busy=true;document.body.classList.add('busy');error('');
  const body=JSON.stringify({operation,payload,request_id:crypto.randomUUID()});
  try{
    let result;
    // Reuse the operation ID when retrying a lost response.
    for(let attempt=0;attempt<2;attempt++){
      try{result=await json('/api/action',{method:'POST',headers:{'Content-Type':'application/json','X-Prototype-Request':'1'},body});break}
      catch(e){if(attempt===0&&e instanceof TypeError)continue;throw e}
    }
    receive(result);toast(result.message+(Object.keys(result.gained).length?` Earned ${gainedText(result.gained)}.`:''));
  }catch(e){error(e.message);try{receive(await json('/api/state'))}catch{}}
  finally{busy=false;document.body.classList.remove('busy')}
}

// Stat sheet layout. Caps come from the balance data.
const STAT_GROUPS=[
  ['OFFENSE',[['physical_attack','Physical Attack'],['magic_attack','Magic Attack'],['attack_speed','Attack Speed','speed'],['accuracy','Accuracy','%'],['crit_chance','Critical Chance','%'],['crit_damage','Critical Damage','%'],['armor_penetration','Armor Penetration','%'],['magic_penetration','Magic Penetration','%'],['physical_damage_bonus','Physical Damage Bonus','%'],['magic_damage_bonus','Magic Damage Bonus','%'],['boss_damage','Boss Damage','%'],['lifesteal','Lifesteal','%']]],
  ['DEFENSE',[['max_hp','Maximum HP'],['defense','Defense'],['magic_resistance','Magic Resistance'],['evasion','Evasion','%'],['crit_resistance','Critical Resistance','%'],['damage_reduction','Damage Reduction','%']]],
  ['UTILITY',[['proc_chance','Equipment Proc Chance','%'],['cooldown_reduction','Cooldown Reduction','%'],['movement_speed','Movement Speed','%']]]];
const STAT_LABEL=Object.fromEntries(STAT_GROUPS.flatMap(([,rows])=>rows.map(([k,l])=>[k,l])));
function statValue(v,kind){return kind==='%'?pct(v):kind==='speed'?`${v.toFixed(2)}/s`:number(Math.round(v))}
function perPointText(attr){return Object.entries(catalog.combat.per_point[attr]).map(([stat,rate])=>{const unit=['attack_speed'].includes(stat)?'/s':['physical_attack','magic_attack','max_hp','defense','magic_resistance'].includes(stat)?'':'%';return `+${rate}${unit} ${STAT_LABEL[stat]||stat}`}).join(' · ')}

function render(){
  $('#gold').textContent=number(state.gold);
  $('#combat-level').textContent=`Combat level ${combatSkill().level} / 150`;
  $('#dev-button').hidden=!state.dev_tools;
  document.querySelectorAll('.menu [data-window]').forEach(b=>b.setAttribute('aria-pressed',String(openWindow===b.dataset.window)));
  renderMonsters();renderArena();renderSetup();renderLog();renderAttributes();renderStats();renderActivity();renderXp();renderWindow();
}

function renderMonsters(){
  const lvl=combatSkill().level,h=hunting();
  $('#monster-list').innerHTML=catalog.monsters.map((m,i)=>{const locked=lvl<m.level,on=h?.rule.monster===m.id;return `<button class="monster-row ${selected===m.id?'selected':''} ${on?'running':''}" data-monster="${m.id}" aria-current="${selected===m.id}"><span class="monster-sigil ${m.attack_type}" aria-hidden="true">${esc(m.name[0])}</span><span class="grow"><span class="line"><strong>${esc(m.name)}</strong><span class="lv ${on?'running':''}">${on?'● ':''}Lv ${m.level}</span></span><span class="sub">${locked?`Requires combat level ${m.level}`:`${esc(m.place)} · ${m.xp} XP`}</span></span><kbd>${i+1}</kbd></button>`}).join('');
}

// Arena: structure is rebuilt on each server update; HP bars, numbers and log animate in tickArena().
function renderArena(){
  const h=hunting(),m=h?h.rule.monster_stats:monsterById(selected),b=state.battle;
  const p=h?h.rule.player:state.fighter.stats,attackStat=(h?h.rule.player.attack_type:style)==='magic'?'magic_attack':'physical_attack';
  const key=b?`${b.start}`:null;if(key!==arenaKey){arenaKey=key;shownEvents=null}  // null: skip replaying events already past
  $('#arena').innerHTML=`<div class="arena-head"><span class="kicker">${h?'HUNTING':'READY'} · ${esc(m.place.toUpperCase())}</span><span id="arena-status" class="arena-status">${h?'':'Choose your style and food, then begin the hunt.'}</span></div>
  <div class="arena-floor">
    <div class="combatant you" id="you"><div class="floaters"></div><div class="combatant-sigil" aria-hidden="true">W</div><div class="combatant-name">Wanderer <small>Combat ${combatSkill().level}</small></div><div class="hpbar"><div id="you-hp" style="width:100%"></div></div><div class="hp-text" id="you-hp-text">${number(p.max_hp)} / ${number(p.max_hp)}</div><div class="combatant-stats">${STAT_LABEL[attackStat]} ${number(Math.round(p[attackStat]))} · ${p.attack_speed.toFixed(2)}/s</div></div>
    <div class="versus"><span>VS</span><small id="encounter-no">${h?`Victories ${number(h.credited)}`:''}</small></div>
    <div class="combatant foe ${m.attack_type}" id="foe"><div class="floaters"></div><div class="combatant-sigil" aria-hidden="true">${esc(m.name[0])}</div><div class="combatant-name">${esc(m.name)} <small>Lv ${m.level}</small></div><div class="hpbar foe-bar"><div id="foe-hp" style="width:100%"></div></div><div class="hp-text" id="foe-hp-text">${number(m.max_hp)} / ${number(m.max_hp)}</div><div class="combatant-stats">${m.attack_type==='magic'?`Magic Attack ${m.magic_attack}`:`Physical Attack ${m.physical_attack}`} · ${m.attack_speed.toFixed(2)}/s</div></div>
  </div>`;
  if(!h&&state.last_action)$('#arena-status').textContent=`Last hunt: ${state.last_action.name} · ${state.last_action.reason} · ${number(state.last_action.cycles)} victories`;
  tickArena();
}
function battleFrame(){
  const b=state.battle;if(!b)return null;
  const t=serverNow()-b.start;
  const events=t<0?[]:b.events.filter(e=>e.t<=t);
  const last=events[events.length-1];
  return {b,t,events,hp:last?last.hp:b.hp,mhp:last?last.mhp:b.monster_hp,over:t>=b.duration,eaten:events.filter(e=>e.by==='food').length};
}
function spawnFloater(target,text,kind){const box=document.querySelector(`#${target} .floaters`);if(!box)return;const el=document.createElement('span');el.className=`float ${kind}`;el.textContent=text;box.append(el);setTimeout(()=>el.remove(),1100)}
function swing(id){const el=$(`#${id}`);if(!el)return;el.classList.remove('swing');void el.offsetWidth;el.classList.add('swing')}
function tickArena(){
  const f=battleFrame();if(!f||!$('#you-hp'))return;
  const {b,t,events,hp,mhp,over}=f;
  $('#you-hp').style.width=`${100*hp/b.max_hp}%`;$('#you-hp-text').textContent=`${number(hp)} / ${number(b.max_hp)}`;
  $('#you-hp').classList.toggle('low',hp<=b.max_hp*catalog.combat.proposed.auto_eat_below_hp_percent/100);
  $('#foe-hp').style.width=`${100*mhp/b.monster_hp}%`;$('#foe-hp-text').textContent=`${number(mhp)} / ${number(b.monster_hp)}`;
  const name=hunting().rule.monster_stats.name;
  $('#foe').classList.toggle('waiting',t<0);$('#foe').classList.toggle('fallen',over&&b.won);$('#you').classList.toggle('fallen',over&&!b.won);
  $('#arena-status').textContent=t<0?`Searching for another ${name}…`:over?(b.won?`Victory! Searching for the next ${name}…`:`Defeated by the ${name}. Your equipment is safe.`):`Fighting · ${duration(t)}`;
  // Animate only events that appeared since the last frame of this encounter.
  if(shownEvents===null)shownEvents=events.length;
  for(const e of events.slice(shownEvents)){
    if(e.by==='player'){swing('you');spawnFloater('foe',e.miss?'Miss':`-${number(e.damage)}`,e.miss?'miss':e.crit?'crit':'hit');if(e.heal)spawnFloater('you',`+${e.heal}`,'heal')}
    else if(e.by==='monster'){swing('foe');spawnFloater('you',e.miss?'Miss':`-${number(e.damage)}`,e.miss?'miss':e.crit?'crit':'hurt')}
    else spawnFloater('you',`+${number(e.heal)} food`,'heal');
  }
  if(events.length!==shownEvents&&logTab==='battle')renderLog();
  shownEvents=events.length;
  // Ask the server to settle shortly after the encounter ends and after the respawn delay.
  for(const [key,at] of [[`${b.start}:end`,b.duration+.3],[`${b.start}:next`,b.duration+hunting().rule.seconds+.3]])if(t>=at&&!syncRequested.has(key)){syncRequested.add(key);sync()}
}

function renderSetup(){
  const m=monsterById(selected),h=hunting(),lvl=combatSkill().level,locked=lvl<m.level,here=h?.rule.monster===m.id;
  const s=state.fighter.stats,f=chosenFood();
  const styleButton=(id,label,stat)=>`<button class="choice" data-style="${id}" aria-pressed="${style===id}" ${here?'disabled':''}><strong>${label}</strong><span>${STAT_LABEL[stat]} ${number(Math.round(s[stat]))}</span></button>`;
  const foodButtons=foods().map(id=>`<button class="choice" data-food="${id}" aria-pressed="${f===id}" ${here?'disabled':''}><strong>${esc(itemName(id))}</strong><span>+${number(catalog.foods[id])} HP · ${number(qty(id))} left</span></button>`).join('')+`<button class="choice" data-food="" aria-pressed="${!f}" ${here?'disabled':''}><strong>No food</strong><span>Hunt until defeated</span></button>`;
  const drops=m.drops.map(d=>`${Math.round(d.chance*100)}% ${esc(itemName(d.item))}`).join(' · ');
  const action=here?`<button class="primary danger" data-stop>Stop hunting</button>`:`<button class="primary" data-hunt="${m.id}" ${locked?'disabled':''}>${locked?`Requires combat level ${m.level}`:h?`Switch to ${esc(m.name)}`:`Hunt the ${esc(m.name)}`}</button>`;
  $('#hunt-setup').innerHTML=`<div class="setup-head"><div><span class="kicker">LEVEL ${m.level} · ${m.attack_type==='magic'?'MAGIC':'PHYSICAL'} ATTACKER</span><h2>${esc(m.name)}</h2><p class="muted">${esc(m.blurb)}</p></div><div class="setup-rewards"><span class="kicker">PER VICTORY</span><strong>+${m.xp} XP · ${m.gold[0]===m.gold[1]?m.gold[0]:m.gold.join('–')} gold</strong><span class="muted">${drops||'No item drops'}</span></div></div>
  <div class="foe-stats">${[['HP',number(m.max_hp)],['Defense',m.defense],['Magic Res.',m.magic_resistance],['Evasion',pct(m.evasion)],['Accuracy',pct(m.accuracy)],['Crit',pct(m.crit_chance)]].map(([k,v])=>`<span><small>${k}</small>${v}</span>`).join('')}</div>
  <div class="setup-grid"><div><span class="kicker">ATTACK STYLE</span><div class="choices">${styleButton('physical','Physical strike','physical_attack')}${styleButton('magic','Magic bolt','magic_attack')}</div></div><div><span class="kicker">FOOD · EATS AT ${catalog.combat.proposed.auto_eat_below_hp_percent}% HP</span><div class="choices">${foodButtons}</div></div></div>
  <div class="setup-foot"><span class="muted">${here?'Hunting continues for up to 8 hours while you are away. No HP regeneration: food and lifesteal are your only healing.':'One hunt at a time, up to 8 hours. Defeat ends the hunt; you never lose equipment.'}</span>${action}</div>`;
}

function battleLines(){
  const f=battleFrame();if(!f)return [];
  const name=hunting().rule.monster_stats.name;
  return f.events.map(e=>{
    const at=`${e.t.toFixed(1)}s`;
    if(e.by==='food')return {at,kind:'loot',text:`You eat ${itemName(hunting().rule.food)} and recover ${number(e.heal)} HP.`};
    if(e.by==='player')return {at,kind:e.miss?'system':e.crit?'quest':'loot',text:e.miss?`You miss the ${name}.`:`${e.crit?'Critical! ':''}You hit the ${name} for ${number(e.damage)}${e.heal?` and drain ${e.heal} HP`:''}.`};
    return {at,kind:e.miss?'system':'fail',text:e.miss?`The ${name} misses you.`:`${e.crit?'Critical! ':''}The ${name} hits you for ${number(e.damage)}.`};
  }).reverse();
}
function renderLog(){
  document.querySelectorAll('#log-tabs [data-log]').forEach(b=>b.setAttribute('aria-selected',String(b.dataset.log===logTab)));
  const h=hunting();
  if(logTab==='battle'){
    $('#log-title').textContent=h?`Encounter ${number(h.index+1)}`:'This encounter';
    const summary=h?`<div class="log-line kind-quest session-line">This hunt: ${number(h.credited)} victories · ${number(h.gold)} gold${Object.entries(h.loot).map(([id,n])=>` · ${n} ${esc(itemName(id))}`).join('')} · ${number(h.eaten)} food eaten</div>`:'';
    const lines=battleLines();
    $('#history').innerHTML=summary+(lines.length?lines.map(l=>`<div class="log-line kind-${l.kind}"><time>${l.at}</time>${esc(l.text)}</div>`).join(''):`<p class="muted">${h?'Looking for the next opponent…':'Start a hunt to see the fight here.'}</p>`);
  }else{
    $('#log-title').textContent='Recent events';
    $('#history').innerHTML=state.history.length?state.history.map(x=>`<div class="log-line kind-${/Defeated/.test(x.message)?'fail':'system'}"><time>${clock(x.at)}</time>${esc(x.message)}</div>`).join(''):'<p class="muted">Nothing here yet.</p>';
  }
}

function renderAttributes(){
  const f=state.fighter,base=catalog.combat.attribute_base;
  $('#attributes').innerHTML=`<div class="sheet-head"><div><span class="kicker">PRIMARY ATTRIBUTES</span><h2>Wanderer</h2></div><div class="points ${f.points_unspent?'has':''}"><strong>${f.points_unspent}</strong><span>points</span></div></div>
  <p class="muted sheet-note">${number(catalog.combat.proposed.attribute_points_per_combat_level)} points per combat level.${hunting()?' Changes apply from your next hunt.':''}</p>
  <div class="attr-list">${catalog.combat.attributes.map(a=>`<div class="attr-row" title="${esc(perPointText(a))} per point"><div class="attr-name"><strong>${title(a)}</strong><small>${esc(perPointText(a))}</small></div><span class="attr-value">${f.attributes[a]}${f.allocated[a]?`<small> (+${f.allocated[a]})</small>`:''}</span><button class="plus" data-allocate="${a}" aria-label="Add one point to ${title(a)}" ${f.points_unspent?'':'disabled'}>+</button></div>`).join('')}</div>
  ${Object.keys(f.allocated).length?'<button class="link-button" data-reset-attributes>Return all points</button>':`<p class="muted sheet-note">Every attribute starts at ${base}.</p>`}`;
}
function renderStats(){
  const s=state.fighter.stats,caps=catalog.combat.caps,weapon=state.equipment.find(e=>e.id===state.equipped);
  $('#stats').innerHTML=`<div class="sheet-head"><div><span class="kicker">COMBAT STATS</span><h2>Derived values</h2></div></div>
  <div class="weapon-line"><span class="kicker">WEAPON</span><span>${weapon?`${esc(catalog.gear[weapon.template].name)} · +${weapon.stat} Physical Attack`:'Unarmed'}</span></div>
  ${STAT_GROUPS.map(([group,rows])=>`<div class="stat-group"><span class="kicker">${group}</span><dl>${rows.map(([k,label,kind])=>`<div class="${s[k]===0?'zero':''}"><dt>${label}</dt><dd>${statValue(s[k],kind)}${caps[k]!==undefined?`<small title="Cap">/${caps[k]}%</small>`:''}</dd></div>`).join('')}</dl></div>`).join('')}`;
}

function renderActivity(){
  const h=hunting();
  if(!h){$('#activity').innerHTML=`<div class="activity-top"><span class="activity-label idle">RESTING</span></div><div class="meta"><span>${state.last_action?esc(`${state.last_action.name} · ${state.last_action.reason}`):'Pick a monster on the left to begin hunting.'}</span></div>`;$('#session').innerHTML='';return}
  $('#activity').innerHTML=`<div class="activity-top"><span class="activity-label">● HUNTING · ${esc(h.rule.name.toUpperCase())}</span><button class="quiet" data-stop>Stop</button></div><div class="meta"><span>${number(h.credited)} victories · ${number(h.gold)} gold · ${h.rule.food?`${number(qty(h.rule.food))} ${esc(itemName(h.rule.food))} left`:'no food'}</span></div>`;
  $('#session').innerHTML=`<div class="meta"><span>Eight-hour hunt</span><span id="remaining"></span></div><div class="progress green"><div id="session-bar"></div></div>`;
  tickSession();
}
function tickSession(){const h=hunting();if(!h||!$('#session-bar'))return;const now=serverNow();$('#session-bar').style.width=`${Math.min(100,100*(now-h.started)/(h.deadline-h.started))}%`;$('#remaining').textContent=`${duration(h.deadline-now)} left`}
function renderXp(){const s=combatSkill();$('#xp').innerHTML=`<div class="meta"><span>Combat ${s.level}</span><span>${s.next?`${number(s.xp)} / ${number(s.next)} XP`:'Mastered'}</span></div><div class="progress"><div style="width:${s.next?100*(s.xp-s.floor)/(s.next-s.floor):100}%"></div></div><div class="note">One hunt · up to 8 hours offline</div>`}

const WINDOWS={inventory:'Inventory & equipment',dev:'Prototype testing tools'};
function windowBody(name){
  if(name==='inventory'){
    const items=Object.entries(state.inventory).filter(([,n])=>n>0);
    return `<div class="section-heading"><h3>Satchel</h3><span class="muted">${items.length} item types</span></div><div class="inventory-grid">${items.map(([id,n])=>`<div class="inventory-item"><span>${esc(itemName(id))}${catalog.foods[id]?` <small class="muted">· +${catalog.foods[id]} HP</small>`:''}</span><strong>${number(n)}</strong></div>`).join('')||'<p class="muted">Your satchel is empty. Monsters drop hides and quartz.</p>'}</div>
    <div class="section-heading"><h3>Weapons</h3><span class="muted">Equipment applies from your next hunt</span></div>${state.equipment.map(e=>`<div class="list-row"><div class="info"><h3>${esc(catalog.gear[e.template].name)}</h3><div class="sub">+${e.stat} Physical Attack (cap ${e.cap})${state.equipped===e.id?' · Equipped':''}</div></div><button class="quiet" data-equip="${e.id}" ${state.equipped===e.id?'disabled':''}>${state.equipped===e.id?'Equipped':'Equip'}</button></div>`).join('')||'<div class="empty">No weapons yet. You fight unarmed.</div>'}`;
  }
  if(name==='dev')return `<p class="muted">Advance this demo save’s clock to test offline hunting, or add testing food. These are not gameplay features.</p><div class="dev-buttons"><button class="quiet" data-advance="60">+1 minute</button><button class="quiet" data-advance="3600">+1 hour</button><button class="quiet" data-advance="28800">+8 hours</button><button class="quiet" data-grant-food>+${catalog.combat.proposed.dev_food_grant.quantity} ${esc(itemName(catalog.combat.proposed.dev_food_grant.item))}</button></div>`;
  return '';
}
function renderWindow(){const w=$('#window');if(!openWindow||(openWindow==='dev'&&!state.dev_tools)){w.hidden=true;return}$('#window-title').textContent=WINDOWS[openWindow];$('#window-body').innerHTML=windowBody(openWindow);w.hidden=false}
function toggleWindow(name){openWindow=openWindow===name?null:name;render();if(openWindow)$('#window .close').focus()}
function selectMonster(id){selected=id;render()}
function hunt(id){
  const payload={action:`fight_${id}`,expected_action:state.action?.id||null,style,food:chosenFood()};
  const start=()=>command('start',payload);
  if(state.action)askConfirmation(`Switch your hunt to the ${monsterById(id).name}? Victories so far are saved; the fight in progress is abandoned.`,start);
  else if(!payload.food)askConfirmation('Hunt without food? HP does not regenerate, so the hunt ends at your first defeat. You never lose equipment.',start);
  else start();
}

document.addEventListener('click',e=>{
  const b=e.target.closest('button');if(!b||b.disabled||busy)return;
  if(b.hasAttribute('data-close')){openWindow=null;render();return}
  if(b.dataset.window){toggleWindow(b.dataset.window);return}
  if(b.dataset.log){logTab=b.dataset.log;renderLog();return}
  if(b.dataset.monster){selectMonster(b.dataset.monster);return}
  if(b.dataset.style){style=b.dataset.style;render();return}
  if(b.dataset.food!==undefined){food=b.dataset.food||null;render();return}
  if(b.dataset.hunt){hunt(b.dataset.hunt);return}
  if(b.hasAttribute('data-stop'))command('stop',{expected_action:state.action?.id||null});
  if(b.dataset.allocate)command('allocate',{points:{[b.dataset.allocate]:1}});
  if(b.hasAttribute('data-reset-attributes'))askConfirmation('Return all allocated attribute points? A hunt in progress keeps the stats it started with.',()=>command('reset_attributes'));
  if(b.dataset.equip)command('equip',{item:b.dataset.equip});
  if(b.dataset.advance)command('advance',{seconds:Number(b.dataset.advance)});
  if(b.hasAttribute('data-grant-food'))command('grant_food');
});
document.addEventListener('keydown',e=>{
  if(!state||e.metaKey||e.ctrlKey||e.altKey||$('#confirm-dialog').open)return;
  if(e.target.closest('input,textarea,select,[contenteditable]'))return;
  if(e.key==='Escape'&&openWindow){openWindow=null;render();return}
  const key=e.key.toLowerCase();
  if(key==='b'){e.preventDefault();toggleWindow('inventory');return}
  if(key==='j'){e.preventDefault();logTab=logTab==='journal'?'battle':'journal';renderLog();return}
  const n=Number(e.key);if(n>=1&&n<=catalog.monsters.length)selectMonster(catalog.monsters[n-1].id);
});
async function boot(){
  try{
    catalog=await json('/api/catalogue');
    if(!catalog.monsters)throw new Error('old server');
    const data=await json('/api/state');receive(data);
    const gained=Object.entries(data.gained);
    if(gained.length)toast(`Welcome back. Your hunt earned ${gainedText(data.gained)}.`);
  }catch(e){setConnection(false);error(e.message==='old server'?'This server predates combat. Restart it to load the combat slice.':'Could not load your adventure. Make sure the local server is running, then refresh.')}
}
setInterval(()=>{if(state){tickArena();tickSession()}},120);setInterval(sync,8000);document.addEventListener('visibilitychange',()=>{if(!document.hidden&&catalog)sync()});boot();
