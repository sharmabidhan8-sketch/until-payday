// Sign-in and storage for the Until payday website. The browser encrypts the
// numbers before they get here, and sends a key derived from the password,
// never the password. This server cannot read what it stores.
import type { D1Database } from "@cloudflare/workers-types";

const SITE = "https://sharmabidhan8-sketch.github.io";
const DAY = 864e5;
const KEEP = 180 * DAY;
const MAX_DATA = 1_300_000;
const MAX_ACCOUNTS = 500;
const te = new TextEncoder();

class Fail extends Error {
  constructor(
    public status: number,
    public code: string,
  ) {
    super(code);
  }
}

const b64 = (u: Uint8Array) => btoa(String.fromCharCode(...u));
const random = (n: number) => b64(crypto.getRandomValues(new Uint8Array(n)));
const sha = async (s: string) =>
  b64(new Uint8Array(await crypto.subtle.digest("SHA-256", te.encode(s))));
const same = (a: string, b: string) => {
  if (a.length !== b.length) return false;
  let d = 0;
  for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return d === 0;
};

async function body(request: Request, max: number): Promise<Record<string, unknown>> {
  if (Number(request.headers.get("content-length") ?? 0) > max) throw new Fail(413, "TOO_BIG");
  const text = await request.text();
  if (text.length > max) throw new Fail(413, "TOO_BIG");
  try {
    const v: unknown = JSON.parse(text);
    if (v && typeof v === "object" && !Array.isArray(v)) return v as Record<string, unknown>;
  } catch {
    // handled below
  }
  throw new Fail(400, "BAD_REQUEST");
}

function login(b: Record<string, unknown>) {
  const { email, pass } = b;
  if (
    typeof email !== "string" ||
    email.length > 120 ||
    email !== email.trim().toLowerCase() ||
    !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)
  )
    throw new Fail(400, "INVALID_EMAIL");
  if (typeof pass !== "string" || !/^[A-Za-z0-9+/]{43}=$/.test(pass))
    throw new Fail(400, "BAD_REQUEST");
  return { email, pass };
}

// Counts one try and refuses when there were too many in the window.
async function count(db: D1Database, key: string, max: number, ms: number) {
  const now = Date.now();
  const row = await db
    .prepare(
      "INSERT INTO tries (k, n, until) VALUES (?1, 1, ?2) ON CONFLICT (k) DO UPDATE SET n = CASE WHEN until < ?3 THEN 1 ELSE n + 1 END, until = CASE WHEN until < ?3 THEN ?2 ELSE until END RETURNING n",
    )
    .bind(await sha(key), now + ms, now)
    .first<{ n: number }>();
  if ((row?.n ?? 1) > max) throw new Fail(429, "TOO_MANY_ATTEMPTS_TRY_LATER");
}

async function session(db: D1Database, uid: string) {
  const token = random(32);
  const now = Date.now();
  await db.batch([
    db.prepare("DELETE FROM sessions WHERE until < ?").bind(now),
    db.prepare("DELETE FROM tries WHERE until < ?").bind(now),
    db
      .prepare("INSERT INTO sessions (hash, uid, until) VALUES (?, ?, ?)")
      .bind(await sha(token), uid, now + KEEP),
  ]);
  return { uid, token };
}

async function who(db: D1Database, request: Request) {
  const token = /^Bearer ([A-Za-z0-9+/=]{44})$/.exec(request.headers.get("authorization") ?? "")?.[1];
  if (!token) throw new Fail(401, "SIGNED_OUT");
  const hash = await sha(token);
  const now = Date.now();
  const s = await db
    .prepare("SELECT uid, until FROM sessions WHERE hash = ? AND until > ?")
    .bind(hash, now)
    .first<{ uid: string; until: number }>();
  if (!s) throw new Fail(401, "SIGNED_OUT");
  if (s.until < now + KEEP - 7 * DAY)
    await db.prepare("UPDATE sessions SET until = ? WHERE hash = ?").bind(now + KEEP, hash).run();
  return { uid: s.uid, hash };
}

async function check(db: D1Database, email: string, pass: string, ip: string) {
  await count(db, `ip ${ip}`, 40, 15 * 6e4);
  await count(db, `both ${ip} ${email}`, 10, 15 * 6e4);
  await count(db, `email ${email}`, 60, 60 * 6e4);
  const a = await db
    .prepare("SELECT uid, salt, hash FROM accounts WHERE email = ?")
    .bind(email)
    .first<{ uid: string; salt: string; hash: string }>();
  const h = await sha(`${a?.salt ?? "none"} ${pass}`);
  if (!a || !same(h, a.hash)) throw new Fail(401, "INVALID_LOGIN_CREDENTIALS");
  await db.prepare("DELETE FROM tries WHERE k = ?").bind(await sha(`both ${ip} ${email}`)).run();
  return a.uid;
}

async function route(request: Request, db: D1Database, path: string): Promise<unknown> {
  const ip = request.headers.get("cf-connecting-ip") ?? "unknown";
  switch (`${request.method} ${path}`) {
    case "POST /api/signup": {
      const { email, pass } = login(await body(request, 1000));
      await count(db, `new ${ip}`, 8, 60 * 6e4);
      const n = await db.prepare("SELECT COUNT(*) AS n FROM accounts").first<{ n: number }>();
      if ((n?.n ?? 0) >= MAX_ACCOUNTS) throw new Fail(403, "OPERATION_NOT_ALLOWED");
      const uid = crypto.randomUUID();
      const salt = random(16);
      const r = await db
        .prepare(
          "INSERT INTO accounts (uid, email, salt, hash, made) VALUES (?, ?, ?, ?, ?) ON CONFLICT (email) DO NOTHING",
        )
        .bind(uid, email, salt, await sha(`${salt} ${pass}`), Date.now())
        .run();
      if (!r.meta.changes) throw new Fail(409, "EMAIL_EXISTS");
      return session(db, uid);
    }
    case "POST /api/login": {
      const { email, pass } = login(await body(request, 1000));
      return session(db, await check(db, email, pass, ip));
    }
    case "POST /api/logout": {
      const { hash } = await who(db, request);
      await db.prepare("DELETE FROM sessions WHERE hash = ?").bind(hash).run();
      return {};
    }
    case "POST /api/delete": {
      const { uid } = await who(db, request);
      const { email, pass } = login(await body(request, 1000));
      if ((await check(db, email, pass, ip)) !== uid) throw new Fail(401, "INVALID_LOGIN_CREDENTIALS");
      await db.batch([
        db.prepare("DELETE FROM vault WHERE uid = ?").bind(uid),
        db.prepare("DELETE FROM sessions WHERE uid = ?").bind(uid),
        db.prepare("DELETE FROM accounts WHERE uid = ?").bind(uid),
      ]);
      return {};
    }
    case "GET /api/vault": {
      const { uid } = await who(db, request);
      const v = await db
        .prepare("SELECT ver, data FROM vault WHERE uid = ?")
        .bind(uid)
        .first<{ ver: number; data: string }>();
      return v ?? { ver: 0, data: null };
    }
    case "POST /api/vault": {
      const { uid } = await who(db, request);
      const { ver, data } = await body(request, MAX_DATA);
      if (
        typeof ver !== "number" ||
        !Number.isSafeInteger(ver) ||
        ver < 0 ||
        typeof data !== "string" ||
        data.length < 40 ||
        !/^[A-Za-z0-9+/]+={0,2}$/.test(data)
      )
        throw new Fail(400, "BAD_REQUEST");
      const r = ver
        ? await db
            .prepare("UPDATE vault SET data = ?, ver = ver + 1 WHERE uid = ? AND ver = ?")
            .bind(data, uid, ver)
            .run()
        : await db
            .prepare("INSERT INTO vault (uid, ver, data) VALUES (?, 1, ?) ON CONFLICT (uid) DO NOTHING")
            .bind(uid, data)
            .run();
      if (!r.meta.changes) throw new Fail(409, "CHANGED");
      return { ver: ver + 1 };
    }
  }
  throw new Fail(404, "NOT_FOUND");
}

export async function accounts(request: Request, db?: D1Database): Promise<Response | null> {
  const { pathname } = new URL(request.url);
  if (!pathname.startsWith("/api/")) return null;
  const headers: Record<string, string> = {
    "cache-control": "no-store",
    "x-content-type-options": "nosniff",
    "strict-transport-security": "max-age=63072000",
    "content-security-policy": "default-src 'none'; frame-ancestors 'none'",
    vary: "Origin",
  };
  const origin = request.headers.get("origin");
  if (origin === SITE) headers["access-control-allow-origin"] = SITE;
  if (request.method === "OPTIONS") {
    if (origin === SITE) {
      headers["access-control-allow-methods"] = "GET, POST";
      headers["access-control-allow-headers"] = "authorization, content-type";
      headers["access-control-max-age"] = "7200";
    }
    return new Response(null, { status: 204, headers });
  }
  try {
    if (origin && origin !== SITE) throw new Fail(403, "BAD_ORIGIN");
    if (!db) throw new Fail(503, "UNAVAILABLE");
    return Response.json(await route(request, db, pathname), { headers });
  } catch (e) {
    if (!(e instanceof Fail)) console.error("accounts", e instanceof Error ? e.name : "error");
    const f = e instanceof Fail ? e : new Fail(500, "SERVER");
    return Response.json({ error: { code: f.code } }, { status: f.status, headers });
  }
}
