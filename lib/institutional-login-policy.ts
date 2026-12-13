export function sourceLoginFailure(status:number){
 const known:Record<number,string>={400:'invalid',401:'credentials',403:'access',409:'identity',423:'locked',428:'mfa',429:'rate'}
 return {error:known[status]||'unavailable',status:known[status]?status:503}
}
export async function launchAfterInstitutionalLogin(api:string,token:string,workspace:string,request:typeof fetch=fetch){
 const deadline=Date.now()+15000
 const attempt=(scope:string)=>request(api+'/api/academy/launch',{
  method:'POST',cache:'no-store',signal:AbortSignal.timeout(Math.max(1,deadline-Date.now())),
  headers:{'content-type':'application/json',authorization:'Bearer '+token,...(scope?{'X-Nexus-Academic-Workspace':scope}:{})},
  body:JSON.stringify({entryMode:'login'})
 })
 let response=await attempt(workspace)
 // A stale role hint may no longer be granted. Only the canonical source may choose the default.
 // Never retry credentials or a service failure, and never assign or modify an account's grants.
 if(response.status===403&&workspace){await response.body?.cancel();response=await attempt('')}
 return response
}
