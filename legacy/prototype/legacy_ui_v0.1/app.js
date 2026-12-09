let state, catalog, view='activities', skill='mining', busy=false, syncedAt=0, toastTimer, pendingConfirmation=null;
const $=selector=>document.querySelector(selector);
const esc=value=>String(value).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const title=s=>s.charAt(0).toUpperCase()+s.slice(1);
const number=n=>Number(n).toLocaleString();
const paths={mining:'M5 8Q14 1 25 9M17 5L8 27M7 26L10 28',woodcutting:'M17 4L7 28M14 6L23 7L27 17L13 15Z',fishing:'M8 5L24 27M9 6Q25 3 24 15Q23 21 19 18',herbalism:'M16 28V8M16 18Q2 18 5 7Q16 7 16 18M16 23Q29 23 27 12Q17 12 16 23',crafting:'M6 9L16 4L26 9L16 15ZM6 9V22L16 28L26 22V9M16 15V28',enhancing:'M16 3L27 15L16 29L5 15ZM5 15H27M16 3L11 15L16 29L21 15Z',cooking:'M6 14H26L23 26H9ZM10 4Q6 8 11 11M18 3Q14 7 19 10',alchemy:'M12 3H20M14 3V13L6 25Q5 29 10 29H23Q28 29 26 25L18 13V3M10 21H23',combat:'M6 27L25 5L26 3L23 4L4 25M9 19L15 25'};
function icon(type){return `<svg viewBox="0 0 32 32" aria-hidden="true"><path d="${paths[type]||paths.crafting}" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>`}
function itemName(id){return catalog.resources[id]?.name||catalog.gear[id]?.name||id}
function itemSkill(id){return catalog.resources[id]?.required_skill||'combat'}
function qty(id){return state.inventory[id]||0}
function skillState(id){return state.skills.find(s=>s.id===id)}
function duration(sec){sec=Math.max(0,Math.floor(sec));const h=Math.floor(sec/3600),m=Math.floor(sec%3600/60),s=sec%60;return h?`${h}h ${m}m`:`${m}m ${String(s).padStart(2,'0')}s`}
function toast(text){if(!text)return;clearTimeout(toastTimer);$('#toast').textContent=text;$('#toast').hidden=false;toastTimer=setTimeout(()=>$('#toast').hidden=true,5000)}
function error(text){$('#error').textContent=text;$('#error').hidden=!text}
async function json(url,options){const response=await fetch(url,options);const data=await response.json();if(!response.ok)throw new Error(data.error||'Could not reach your save.');return data}
function receive(data){state=data;syncedAt=performance.now();$('#connection').textContent='Saved on this computer';render()}
async function sync(){if(!catalog||busy||document.hidden)return;try{receive(await json('/api/state'));error('')}catch(e){$('#connection').textContent='Connection interrupted';error('Your server is unavailable. Saved actions will resume when it reconnects.')}}
function askConfirmation(text,action){pendingConfirmation=action;$('#confirm-text').textContent=text;$('#confirm-dialog').showModal();}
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
  document.querySelectorAll('#main-nav button').forEach(b=>b.classList.toggle('active',b.dataset.view===view));
  $('#skill-nav').innerHTML=state.skills.map(s=>`<button class="skill-button ${view==='activities'&&skill===s.id?'active':''}" data-skill="${s.id}" ${s.id==='combat'?'disabled title="Combat is planned for the next slice"':''}><span>${s.id==='combat'?'⚔':'◇'}</span>${title(s.id)}<span class="skill-level">${s.level} / 150</span></button>`).join('');
  renderActivity();renderContent();renderQuest();
  $('#history').innerHTML=state.history.length?state.history.slice(0,4).map(h=>`<div class="log-entry">${esc(h.message)}<span>${new Date(h.at*1000).toLocaleTimeString([],{hour:'2-digit',minute:'2-digit'})}</span></div>`).join(''):'<p class="muted">Your trail begins with one small step. Choose an activity to start.</p>';
  $('#dev-panel').hidden=!state.dev_tools;
}
function renderActivity(){
  const a=state.action;
  if(!a){$('#activity-panel').innerHTML=`<div class="row"><div><div class="section-kicker">YOUR CURRENT ACTIVITY</div><h2 class="active-title">A moment to choose your path</h2></div><span class="pill">RESTING</span></div><p class="muted">${state.last_action?esc(state.last_action.name+' · '+state.last_action.reason):'Choose a skill below. Your character keeps working while you are away.'}</p><div class="activity-bottom"><span>One activity at a time</span><span>Up to 8 hours offline</span></div>`;return}
  $('#activity-panel').innerHTML=`<div class="row"><div><div class="section-kicker">${esc(a.rule.skill.toUpperCase())} · CURRENT ACTIVITY</div><h2 class="active-title">${esc(a.rule.name)}</h2></div><span class="pill">IN PROGRESS</span></div><div class="activity-meta"><span id="cycle-label"></span><span id="remaining"></span></div><div class="progress"><div id="cycle-bar"></div></div><div class="activity-bottom"><span>${number(a.credited)} cycles saved · +${a.rule.xp} XP / cycle</span><button class="quiet-button" data-stop>Stop activity</button></div>`;tick();
}
function tick(){if(!state?.action)return;const a=state.action,now=state.now+(performance.now()-syncedAt)/1000,end=Math.min(now,a.deadline);const phase=Math.max(0,(end-a.started)%a.rule.seconds);if($('#cycle-bar'))$('#cycle-bar').style.width=`${now>=a.deadline?100:phase/a.rule.seconds*100}%`;if($('#cycle-label'))$('#cycle-label').textContent=now>=a.deadline?'Session finished · syncing saved rewards':`Next cycle in ${Math.ceil(a.rule.seconds-phase)}s`;if($('#remaining'))$('#remaining').textContent=`${duration(a.deadline-now)} remaining`}
function renderContent(){
  if(view==='activities'){
    const s=skillState(skill),percent=s.next?100*(s.xp-s.floor)/(s.next-s.floor):100;
    $('#content').innerHTML=`<div class="section-heading"><div><h2>${title(skill)}</h2><p class="muted">${skill==='crafting'||skill==='enhancing'?'Practice builds mastery. Making equipment is instant.':'Quiet effort. Lasting progress.'}</p></div><span class="small-label">LEVEL ${s.level} / 150</span></div><div class="activity-meta"><span>${number(s.xp)} XP</span><span>${s.next?number(s.next-s.xp)+' XP to next level':'Mastered'}</span></div><div class="progress gold" style="margin-bottom:20px"><div style="width:${percent}%"></div></div><div class="cards">${catalog.actions.filter(a=>a.skill===skill).map(a=>{
      const locked=s.level<a.level,active=state.action?.rule.id===a.id,available=Object.entries(a.inputs).every(([id,n])=>qty(id)>=n);
      return `<article class="action-card ${active?'selected':''} ${locked?'locked':''}"><div class="item-top"><div class="item-icon">${icon(skill)}</div><span class="level-tag">LV. ${a.level}</span></div><h3>${esc(a.name)}</h3><div class="description">${Object.keys(a.inputs).length?Object.entries(a.inputs).map(([id,n])=>`${n} × ${esc(itemName(id))}`).join(' · '):'Hearthmeadow · '+(a.id.endsWith('02')?'Northern trail':'Village outskirts')}</div><div class="card-stats"><span><strong>${a.seconds}s</strong> / cycle</span><span><strong>+${a.xp}</strong> XP</span></div><button class="primary" data-start="${a.id}" ${locked||active||!available?'disabled':''}>${locked?'Unlocks at level '+a.level:active?'Working here':!available?'Materials needed':a.verb+' '+esc(a.name)}</button></article>`}).join('')}</div>`;
  }else if(view==='workshop'){
    $('#content').innerHTML=`<div class="section-heading"><div><h2>The village workshop</h2><p class="muted">Craft instantly. Train your skill separately to improve rolls.</p></div></div><div class="cards">${catalog.recipes.map(r=>{const can=r.inputs.every(i=>qty(i.item_id)>=i.quantity);const gear=catalog.gear[r.output_id];return `<article class="action-card"><div class="item-top"><div class="item-icon">${icon(gear?'combat':'crafting')}</div><span class="level-tag">LV. ${r.required_level}</span></div><h3>${esc(itemName(r.output_id))}</h3><div class="cost">${r.inputs.map(i=>`<span class="${qty(i.item_id)<i.quantity?'missing':''}">${i.quantity} × ${esc(itemName(i.item_id))} (${qty(i.item_id)})</span>`).join('<br>')}</div><div class="description">${gear?`${gear.initial_min}–${gear.initial_max} base attack · cap ${gear.absolute_cap}<br>${gear.enhancement_attempts} enhancement attempts`:'Instant preparation · no skill XP'}</div><button class="primary" data-craft="${r.id}" ${can?'':'disabled'}>Craft one</button></article>`}).join('')}</div>`;
  }else if(view==='inventory'){
    const items=Object.entries(state.inventory).filter(([,n])=>n>0);
    $('#content').innerHTML=`<div class="section-heading"><div><h2>Your satchel</h2><p class="muted">Gathered, made, and earned along the way.</p></div><span class="small-label">${items.length} MATERIAL TYPES</span></div>${items.length?`<div class="inventory-grid">${items.map(([id,n])=>`<div class="inventory-item"><div class="item-icon">${icon(itemSkill(id))}</div><div><strong>${esc(itemName(id))}</strong><small>${title(catalog.resources[id]?.family||'Material')}</small></div><span class="amount">${number(n)}</span></div>`).join('')}</div>`:'<div class="empty">Your satchel is waiting to be filled.<br>Start mining or explore another skill.</div>'}<h2 style="margin-top:26px">Equipment</h2>${state.equipment.map(e=>{const t=catalog.gear[e.template],u=(skillState('enhancing').level-1)/149;return `<article class="gear-card"><div class="row"><h3>${esc(t.name)}</h3><span class="pill">${state.equipped===e.id?'EQUIPPED':'WEAPON'}</span></div><p class="muted">${e.stat} attack / ${e.cap} absolute cap · ${e.attempts} attempts left</p><div class="description muted">Enhance: 1 Quartz · ${Math.round((.55+.4*u)*100)}% success<br>Failure uses an attempt. Equipment is never destroyed.</div><div class="gear-actions"><button class="quiet-button" data-equip="${e.id}" ${state.equipped===e.id?'disabled':''}>Equip</button><button class="primary" data-enhance="${e.id}" ${!e.attempts||e.stat>=e.cap||qty('gem_01')<1?'disabled':''}>Enhance</button></div></article>`}).join('')||'<p class="muted">Craft your first sword at the workshop.</p>'}`;
  }else{
    $('#content').innerHTML=`<div class="section-heading"><h2>The Hearthmeadow journal</h2><span class="small-label">PERMANENT CHAPTER</span></div><article class="panel chapter"><div class="section-kicker">CHAPTER I</div><h2 style="margin-top:8px">A mark beneath the copper</h2><p>You arrived with an empty satchel and no particular destination. Mara, the village smith, offered a little work: copper from the hillside and willow from the brook.</p><p>“The old well has been humming again,” she said, almost to herself. “Probably the wind. Bring me those materials, and we’ll make something useful.”</p>${state.quest>=1?'<p>The copper carries a tiny branching mark. Mara lays three pieces of quartz beside it. The crystals answer with a faint warmth. “Forge a blade,” she says. “Let’s see if the mark survives the fire.”</p>':''}${state.quest>=2?'<p>The mark survives. It is no scratch: it is a map. A single line runs from the edge of your blade toward a circle beneath the old well.</p><p><strong>End of the prototype chapter.</strong> Your progress is saved. The next chapter has not been built yet.</p>':''}</article>`;
  }
}
function renderQuest(){
  const step=state.quest,ready=step===0?qty('ore_01')>=6&&qty('wood_01')>=4:state.equipment.some(e=>e.template==='gear_sword_01');
  $('#quest').innerHTML=`<div class="section-kicker">${step===2?'CHAPTER COMPLETE':'YOUR STORY'}</div><h2>A mark beneath the copper</h2><div class="npc-row"><div class="quest-portrait">M</div><div><strong>Mara</strong><span>The village smith</span></div></div><p class="quote">${step===0?'“A little copper, a little willow. Every good blade begins with a walk.”':step===1?'“There’s a mark in this ore. Make a blade—and see what the fire reveals.”':'“That isn’t a scratch. It’s the old well. Why would anyone hide a map in copper?”'}</p>${step===0?`<div class="objective ${qty('ore_01')>=6?'complete':''}"><span>Deliver Copper Ore</span><span>${Math.min(6,qty('ore_01'))} / 6</span></div><div class="objective ${qty('wood_01')>=4?'complete':''}"><span>Deliver Willow Logs</span><span>${Math.min(4,qty('wood_01'))} / 4</span></div>`:step===1?`<div class="objective ${ready?'complete':''}"><span>Craft a Copper Sword</span><span>${ready?'1':'0'} / 1</span></div>`:''}<div class="quest-rewards">${step===0?'REWARD · 50 gold + 3 Quartz':step===1?'REWARD · 100 gold · keep your blade':'The next chapter is still being written.'}</div>${step<2?`<button class="primary" data-quest ${ready?'':'disabled'}>${step===0?'Deliver materials':'Show Mara your blade'}</button>`:'<button class="quiet-button" data-view="journal">Read the chapter</button>'}`;
}
document.addEventListener('click',e=>{
  const b=e.target.closest('button');if(!b||b.disabled||busy)return;
  if(b.dataset.view){view=b.dataset.view;render();return}
  if(b.dataset.skill){skill=b.dataset.skill;view='activities';render();return}
  if(b.dataset.start){const payload={action:b.dataset.start,expected_action:state.action?.id||null};if(state.action){askConfirmation('Switch activities? Completed cycles are saved; the unfinished cycle is discarded.',()=>command('start',payload));return}command('start',payload)}
  if(b.hasAttribute('data-stop'))command('stop',{expected_action:state.action?.id||null});
  if(b.dataset.craft)command('craft',{recipe:b.dataset.craft});
  if(b.dataset.equip)command('equip',{item:b.dataset.equip});
  if(b.dataset.enhance)askConfirmation('Use 1 Quartz and one enhancement attempt? Failure also uses the attempt. Your equipment will not be destroyed.',()=>command('enhance',{item:b.dataset.enhance}));
  if(b.hasAttribute('data-quest'))command('quest');
  if(b.dataset.advance)command('advance',{seconds:Number(b.dataset.advance)});
});
async function boot(){try{catalog=await json('/api/catalogue');const data=await json('/api/state');receive(data);const gained=Object.entries(data.gained);if(gained.length)toast('Welcome back. Saved '+gained.map(([id,n])=>`${number(n)} ${itemName(id)}`).join(', ')+'.')}catch(e){error('Could not load your adventure. Make sure the local server is running, then refresh.')}}
setInterval(tick,250);setInterval(sync,8000);document.addEventListener('visibilitychange',()=>{if(!document.hidden&&catalog)sync()});boot();
