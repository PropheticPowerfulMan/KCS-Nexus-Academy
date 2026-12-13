import test from 'node:test'
import assert from 'node:assert/strict'
import {sourceLoginFailure,launchAfterInstitutionalLogin} from '../lib/institutional-login-policy.ts'
test('source error status is preserved without calling a real account',()=>{
 for(const [status,error] of [[400,'invalid'],[401,'credentials'],[403,'access'],[409,'identity'],[423,'locked'],[428,'mfa'],[429,'rate']])assert.deepEqual(sourceLoginFailure(status),{status,error})
 for(const status of [404,405,500,502,503,504])assert.deepEqual(sourceLoginFailure(status),{status:503,error:'unavailable'})
})
test('a valid selected workspace is preserved',async()=>{
 const calls=[];const request=async(url,options)=>{calls.push(options);return new Response('{}',{status:200})}
 assert.equal((await launchAfterInstitutionalLogin('http://source','test-token','teacher',request)).status,200)
 assert.equal(calls.length,1);assert.equal(calls[0].headers['X-Nexus-Academic-Workspace'],'teacher')
})
test('a stale role hint falls back only to source-authorized default',async()=>{
 const scopes=[];const request=async(url,options)=>{scopes.push(options.headers['X-Nexus-Academic-Workspace']||'');return new Response('{}',{status:scopes.length===1?403:200})}
 assert.equal((await launchAfterInstitutionalLogin('http://source','test-token','principal',request)).status,200)
 assert.deepEqual(scopes,['principal',''])
})
test('no granted workspace remains forbidden',async()=>{
 let count=0;const request=async()=>{count++;return new Response('{}',{status:403})}
 assert.equal((await launchAfterInstitutionalLogin('http://source','test-token','principal',request)).status,403);assert.equal(count,2)
})
test('service failures and credential rejection are never retried',async()=>{
 for(const status of [401,423,428,429,500,503]){let calls=0;const request=async()=>{calls++;return new Response('{}',{status})};assert.equal((await launchAfterInstitutionalLogin('http://source','test-token','teacher',request)).status,status);assert.equal(calls,1)}
})
test('default workspace denial is not retried',async()=>{
 let calls=0;const request=async()=>{calls++;return new Response('{}',{status:403})}
 await launchAfterInstitutionalLogin('http://source','test-token','',request);assert.equal(calls,1)
})
