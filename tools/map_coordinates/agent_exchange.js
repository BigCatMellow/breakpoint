  // Agent exchange: original code, within the existing sighting closure.
  const exchange=document.createElement('section');
  exchange.innerHTML='<h2>AGENT EXCHANGE</h2><label>Test / task<input id="exTask" maxlength="180" placeholder="e.g. Verify Sentinel patrol size"></label><label>Game build / mod revision<input id="exBuild" maxlength="120" placeholder="Optional"></label><label>Mode<select id="exMode"><option>Unknown</option><option>Story</option><option>Conquest</option></select></label><label>Position confidence<select id="exQuality"><option>Estimated from map</option><option>Matched visible terrain</option><option>Exact map selection</option></select></label><div class="waypoint-tools"><button id="exCopy">Copy agent brief</button><button id="exExport">Export session</button><button id="exImport">Merge session</button><input id="exFile" type="file" accept=".json,application/json" hidden></div><p id="exStatus" role="status"></p>';
  document.querySelector('aside').prepend(exchange);
  const ex=id=>document.getElementById(id);
  function exchangePoint(p){return {x:Number(number(p.x)),y:Number(number(p.y))}}
  function exchangeNear(p){
    const candidates=[...refs,...SOURCE_POINTS];
    const rows=candidates.map(r=>{const dx=p.x-r.x,dy=p.y-r.y,d=Math.hypot(dx,dy)*1000/W;const bearing=(Math.atan2(dx,-dy)*180/Math.PI+360)%360;return {name:r.name,province:r.province||'',kind:r.kind,source_id:r.id||null,...exchangePoint(r),distance_grid:Number(d.toFixed(3)),bearing_deg:d<.0005?null:Math.round(bearing)%360,position_method:r.position_method||'registered reference'}}).sort((a,b)=>a.distance_grid-b.distance_grid||a.name.localeCompare(b.name));
    return {bivouacs:rows.filter(r=>r.kind==='Bivouac').slice(0,3),sites:rows.filter(r=>['Checkpoint','Military / base candidate','Base'].includes(r.kind)).slice(0,3),nearest:rows.slice(0,5)};
  }
  function exchangeData(){
    return {version:1,kind:'auroa-agent-session',map_id:ID,units:'normalized image-grid units; not meters',created_at:new Date().toISOString(),task:ex('exTask').value,build:ex('exBuild').value,mode:ex('exMode').value,position_quality:ex('exQuality').value,selected:pin?exchangePoint(pin):null,nearby:pin?exchangeNear(pin):null,waypoints:wpData().waypoints,landmarks:refData().landmarks,sightings:sightData().sightings,route_loop:ex('routeLoop').checked};
  }
  function agentBrief(){
    const d=exchangeData(),lines=['AUROA agent brief — '+ID,'Units: image-grid; not game meters','Task: '+(d.task||'unspecified'),'Build/mod: '+(d.build||'unknown'),'Mode: '+d.mode,'Position confidence: '+d.position_quality,'Selected: '+(pin?ID+' '+label(pin):'none')];
    if(d.nearby)for(const [name,rows] of Object.entries(d.nearby)){lines.push(name+':');for(const r of rows)lines.push('- '+r.name+' '+(r.source_id||'')+' X='+r.x.toFixed(3)+' Y='+r.y.toFixed(3)+' | '+r.distance_grid.toFixed(3)+' grid units, selected relative to reference '+(r.bearing_deg===null?'at reference':r.bearing_deg+'°')+' | '+r.position_method)}
    const note=ex('sightingNote').value.trim(),count=ex('sightingCount').value.trim();
    if(pin&&(note||count))lines.push('Draft observation (not saved): '+ex('sightingType').value+'; count '+(count||'unknown')+'; '+note);
    const recent=d.sightings.slice().sort((a,b)=>String(b.ts).localeCompare(String(a.ts))).slice(0,5);
    if(recent.length){lines.push('Most recent saved sightings:');for(const s of recent)lines.push('- '+s.ts+' '+s.type+' count '+(s.count??'unknown')+' X='+s.x.toFixed(3)+' Y='+s.y.toFixed(3)+' '+s.note)}
    lines.push('Saved waypoints: '+d.waypoints.length,'Sightings: '+d.sightings.length,'Use exported session JSON for full observations. Do not infer runtime formation IDs from proximity.');
    return lines.join('\n');
  }
  function mergeExchange(d){
    if(!d||d.kind!=='auroa-agent-session'||d.version!==1||d.map_id!==ID)throw Error('Session is incompatible or has a different map ID.');
    const incomingW=validateWp({version:1,map_id:ID,waypoints:d.waypoints});
    const incomingR=validateRefs({version:1,map_id:ID,landmarks:d.landmarks}).map(r=>canonicalLegacy(r,validateRefs(BUILTIN_REFS)));
    const incomingS=validateSightings({version:1,map_id:ID,sightings:d.sightings});
    if(incomingS.some(s=>s.count!==''&&(!Number.isInteger(Number(s.count))||Number(s.count)<1||Number(s.count)>99)))throw Error('Invalid sighting count.');
    let selected=null;if(d.selected!==null){const p=d.selected;if(!p||![p.x,p.y].every(v=>Number.isFinite(v)&&v>=0&&v<=1000))throw Error('Invalid selected position.');selected={x:p.x*W/1000,y:p.y*W/1000}}
    const w=waypoints.slice();for(const p of incomingW)if(!w.some(q=>sameWp(q,p)))w.push(p);
    const rr=mergeNamed(refs,incomingR),s=sightings.slice(),seen=new Set(s.map(v=>v.id));let conflicts=rr.conflicts;for(const p of incomingS){if(!seen.has(p.id)){s.push(p);seen.add(p.id)}else{const old=s.find(v=>v.id===p.id);if(!samePoint(old,p)||old.type!==p.type||old.note!==p.note||String(old.count)!==String(p.count))conflicts++}}
    if(w.length>WP_MAX||s.length>S_MAX)throw Error('Session would exceed local limits.');
    const added=[w.length-waypoints.length,rr.merged.length-refs.length,s.length-sightings.length];
    waypoints=w;refs=rr.merged;sightings=s;
    for(const [id,key,max] of [['exTask','task',180],['exBuild','build',120]])if(!ex(id).value&&typeof d[key]==='string')ex(id).value=d[key].slice(0,max);
    changed('Session waypoints merged.');refsChanged('Session references merged.');sightingsChanged('Session sightings merged.');
    if(selected)focusPoint(selected);
    ex('exStatus').textContent='Added '+added.join(' / ')+' waypoints / references / sightings; '+conflicts+' conflicts skipped. Existing route order and mode preserved.';
  }
  const saveOriginal=ex('saveSighting').onclick;
  ex('saveSighting').onclick=()=>{const v=ex('sightingCount').value.trim();if(v&&(!Number.isInteger(Number(v))||Number(v)<1||Number(v)>99)){sMsg('Count must be a whole number from 1 to 99, or blank.');return}saveOriginal()};
  ex('exCopy').onclick=()=>copyText(agentBrief(),'Agent brief copied.');
  ex('exExport').onclick=()=>{const u=URL.createObjectURL(new Blob([JSON.stringify(exchangeData(),null,2)],{type:'application/json'})),a=document.createElement('a');a.href=u;a.download='auroa-agent-session.json';a.click();setTimeout(()=>URL.revokeObjectURL(u),1000)};
  ex('exImport').onclick=()=>ex('exFile').click();
  ex('exFile').onchange=async()=>{const f=ex('exFile').files[0];if(!f)return;try{if(f.size>2000000)throw Error('Session file too large.');mergeExchange(JSON.parse(await f.text()))}catch(e){ex('exStatus').textContent=e.message}finally{ex('exFile').value=''}};
