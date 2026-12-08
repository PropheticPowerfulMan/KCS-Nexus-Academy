"use client";
import { AcademyWorkspace } from "./live-workspace";
import type { AcademyContext, AcademyIdentity } from "@/lib/academy-auth";
export function RoleDashboard({
  identity,
  context,
  initialSection,
}: {
  identity: AcademyIdentity;
  context: AcademyContext | null;
  initialSection?:'library';
}) {
  return <AcademyWorkspace identity={identity} initialContext={context} initialSection={initialSection} />;
}
