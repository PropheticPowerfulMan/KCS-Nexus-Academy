import { NextRequest, NextResponse } from "next/server";
export const runtime = "nodejs";

// Both entry points authenticate the same school identity. Their password stores
// remain independent: the selected mode never tries or updates another store.
export async function POST(request: NextRequest) {
  const publicOrigin = new URL(process.env.ACADEMY_PUBLIC_URL || request.nextUrl.origin).origin;
  const json = request.headers.get("accept")?.includes("application/json");
  let workspace = "", section = "", mode = "institutional";
  const fail = (code: string, status = 401) => {
    if (json) return NextResponse.json({ error: code }, { status, headers: { "Cache-Control": "no-store" } });
    const url = new URL("/login", publicOrigin);
    url.searchParams.set("error", code);
    if (workspace) url.searchParams.set("workspace", workspace);
    if (section) url.searchParams.set("section", section);
    url.searchParams.set("credentialMode", mode);
    return NextResponse.redirect(url, 303);
  };
  try {
    const origin = request.headers.get("origin");
    if (origin && origin !== publicOrigin) return fail("origin", 403);
    const form = await request.formData();
    const identifier = String(form.get("identifier") || "").trim();
    const password = String(form.get("password") || "");
    const requested = String(form.get("workspace") || "");
    workspace = ["teacher", "principal", "senior", "superadmin", "student"].includes(requested) ? requested : "";
    section = form.get("section") === "library" ? "library" : "";
    mode = form.get("credentialMode") === "academy" ? "academy" : "institutional";
    const twoFactorCode = String(form.get("twoFactorCode") || "").trim();
    if (!identifier || !password || identifier.length > 254 || password.length > 256 || (twoFactorCode && !/^\d{6}$/.test(twoFactorCode))) return fail("invalid", 400);
    const api = process.env.NEXUS_API_URL?.replace(/\/$/, "");
    if (!api) return fail("unavailable", 503);
    const login = await fetch(api + (mode === "academy" ? "/api/auth/application/login" : "/api/auth/login"), {
      method: "POST", cache: "no-store", signal: AbortSignal.timeout(20000),
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ identifier, password, twoFactorCode: twoFactorCode || undefined, ...(mode === "academy" ? { application: "KCS_ACADEMY" } : {}) }),
    });
    if (!login.ok) return fail(login.status === 428 ? "mfa" : login.status === 429 ? "rate" : login.status >= 500 ? "unavailable" : "credentials", login.status === 428 ? 428 : login.status === 429 ? 429 : login.status >= 500 ? 503 : 401);
    const payload = await login.json() as { data?: { token?: string } };
    if (!payload.data?.token) return fail("session", 502);
    const launch = await fetch(api + "/api/academy/launch", {
      method: "POST", cache: "no-store", signal: AbortSignal.timeout(15000),
      headers: { "content-type": "application/json", authorization: "Bearer " + payload.data.token, ...(workspace ? { "X-Nexus-Academic-Workspace": workspace } : {}) },
      body: JSON.stringify({ entryMode: "login" }),
    });
    if (!launch.ok) return fail(launch.status === 403 ? "access" : "unavailable", launch.status === 403 ? 403 : 503);
    const handoff = await launch.json() as { data?: { url?: string } };
    if (!handoff.data?.url) return fail("launch", 502);
    const destination = new URL(handoff.data.url);
    if (destination.origin !== publicOrigin || destination.pathname !== "/api/auth/callback") return fail("launch", 502);
    if (section) destination.searchParams.set("section", section);
    if (json) return NextResponse.json({ redirect: destination.toString() }, { headers: { "Cache-Control": "no-store" } });
    return NextResponse.redirect(destination, 303);
  } catch { return fail("unavailable", 503); }
}
