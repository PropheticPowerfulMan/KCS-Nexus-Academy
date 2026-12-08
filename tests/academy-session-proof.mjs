import fs from 'node:fs';import assert from 'node:assert/strict';
const f=JSON.parse(fs.readFileSync('/qa/fixtures.private.json')),base='http://127.0.0.1:5000/api',all={};assert.equal(new URL(process.env.DATABASE_URL).pathname,'/calendar_meetings_stage_20261208');
for(const [key,workspace]of [['root','superadmin'],['teacher','teacher'],['learner','student']]){
 const l=await fetch(base+'/academy/launch',{method:'POST',headers:{authorization:'Bearer '+f.users[key].token,'X-Nexus-Academic-Workspace':workspace}}),lb=await l.json();assert.equal(l.status,200,JSON.stringify(lb));const ticket=new URL(lb.data.url).searchParams.get('ticket');
 const r=await fetch(base+'/academy/nexus-session/exchange',{method:'POST',headers:{'content-type':'application/json','x-api-key':process.env.ACADEMY_INTEGRATION_KEY},body:JSON.stringify({ticket})}),b=await r.json();assert.equal(r.status,200);assert.equal(b.data.identity.nexusWorkspace,workspace);all[key]=b.data;
}
fs.writeFileSync('/qa/academy-fixtures.private.json',JSON.stringify(all),{mode:0o600});console.log('ACADEMY_VERIFIED_SYNTHETIC_SESSIONS_READY');
