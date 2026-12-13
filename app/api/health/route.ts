import {NextResponse} from 'next/server';
export const runtime='nodejs';
export async function GET(){
 const api=process.env.NEXUS_API_URL?.replace(/\/$/,''),key=process.env.ACADEMY_INTEGRATION_KEY;
 const configured=Boolean(api&&key);let available=false;
 if(configured)try{
  const response=await fetch(api+'/api/academy/readiness',{cache:'no-store',headers:{'x-api-key':key!},signal:AbortSignal.timeout(4000)});
  const body=await response.json();available=response.ok&&body.data?.ready===true&&body.data?.durableSessions===true;
 }catch{}
 return NextResponse.json({status:available?'healthy':'degraded',service:'kcs-nexus-academy',ssoConfigured:configured,identityAvailable:available},{status:available?200:503,headers:{'Cache-Control':'no-store'}});
}
