export type AcademicWorkspace='superadmin'|'principal'|'senior'|'teacher'|'student'|'parent'|'staff'|'media'|'discipline'
const scopes={superadmin:{role:'SUPER_ADMIN',path:'/admin'},principal:{role:'ADMIN',path:'/admin'},senior:{role:'ADMIN',path:'/portal/senior'},teacher:{role:'TEACHER',path:'/portal/teacher'},student:{role:'STUDENT',path:'/portal/student'},parent:{role:'PARENT',path:'/portal/parent'},staff:{role:'STAFF',path:'/portal/staff'},media:{role:'MEDIA',path:'/portal/media'},discipline:{role:'DISCIPLINE',path:'/portal/discipline'}} as const
export function applyAcademyAccess<T extends {role:string}>(identity:T,access:unknown){
 if(!access||typeof access!=='object')return null
 const value=access as {workspace?:unknown;role?:unknown};if(typeof value.workspace!=='string'||!Object.prototype.hasOwnProperty.call(scopes,value.workspace))return null
 const workspace=value.workspace as AcademicWorkspace,scope=scopes[workspace];if(scope.role!==value.role)return null
 return {...identity,role:scope.role,nexusWorkspace:workspace,nexusReturnPath:scope.path}
}
