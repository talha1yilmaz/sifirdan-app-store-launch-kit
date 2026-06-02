---
name: predeploy-audit
description: >-
  Pre-deploy audit for a mobile app backed by an API server (typically Expo/React
  Native + Node/Express, shipped via EAS to the App Store / Play Store, with the
  backend on a PaaS like Render, Railway, Fly, or a managed DB like Supabase).
  Catches the class of runtime bugs that pass typecheck but break in production —
  especially the ones that appear AFTER an infrastructure migration: stale or
  hardcoded backend URLs left pointing at a dead host, auth-token storage keys
  that disagree between the REST client and the socket client, features wired to
  dead endpoints, a missing App Store reviewer demo account, empty seed data on a
  fresh database, bundle-id / Apple-audience mismatches, and secrets committed to
  the repo. Use this BEFORE every EAS build or store submission, and whenever the
  user says "deploy", "build", "submit", "ship it", "release", "yeni build", or
  right after moving the backend host or database. Do NOT skip it because the code
  "looks fine" or typecheck passed — every bug in this class is invisible until
  runtime, and a build+submit cycle is slow and costly to redo.
---

# Pre-Deploy Audit

## Why this skill exists

Typecheck and a clean build tell you the code *compiles*. They say nothing about
whether the app can actually *reach* its backend, *authenticate*, or *show data*.

The most painful bugs in a mobile-app-plus-backend project are the ones that
survive every static check and only surface when a real device hits the live
server — and the feedback loop is brutal: you build (~10 min), submit, install,
tap the broken screen, and only then discover it. This skill front-loads that
discovery so you find the bug in seconds, not after a full release cycle.

This class of bug clusters around **infrastructure migrations**. When the backend
moves (Railway → Render), or the database is recreated (a fresh Postgres or
Supabase project), the *code* keeps the old assumptions: a hardcoded URL here, a
storage key there, a reviewer account that lived only in the old database. Each
one passes typecheck. Each one breaks a feature at runtime.

Your job: run the checks below, then give a clear **GO / NO-GO** verdict with
every finding tied to a file and line and a concrete fix.

## How to run

Work in two phases. **Phase 1 (static)** always runs — it only reads the repo.
**Phase 2 (live)** runs only if you can determine the production base URL (from
the app's config file, or by asking the user). Phase 2 sends real requests to the
live server, so confirm the URL looks right before hitting it.

First, orient yourself: find the app's config / constants file (where the backend
URL lives), the API client, and any realtime/socket client. These three are where
most findings hide.

## Phase 1 — Static checks (read-only)

### 1. Stale or hardcoded backend hosts
The single most common migration bug. Search the app source (exclude
`node_modules`, build dirs, and docs) for any URL-like host string:

- Look for old PaaS domains: `railway.app`, `up.railway`, `herokuapp`, `onrender`,
  `fly.dev`, plus any raw `https?://` host.
- Compare every hit against the **canonical** production URL defined in config.
- **Finding** if any backend URL is hardcoded somewhere instead of derived from
  the one config value, OR points at a host that is not the current one.

Docs/markdown and separate admin dashboards may legitimately mention an old host —
note them as info, not blockers. The blocker is a *stale host in shipping app code*.

### 2. Single source of truth for the backend URL
Every outbound connection should derive from one config value. Check that:
- the REST client,
- the socket / realtime client,
- any standalone `fetch(...)` calls,

all reference the same config constant (e.g. `PROD_URL`) rather than re-declaring
a literal. A socket URL is often the base *without* the API's `/api` suffix —
verify the derivation is correct, not just present.

### 3. Auth-token storage-key consistency
A token written under one key and read under another silently fails: the reader
gets `null`, and the server rejects the request/connection. This is invisible to
typecheck because both keys are valid strings.

- List every `AsyncStorage`/`localStorage`/secure-store `setItem` key for the auth
  token (usually set on login/register).
- List every `getItem`/`removeItem` of a token across the app — **especially the
  socket client**, which is often written separately and drifts.
- **Finding** if the read key ≠ the write key anywhere.

### 4. Identity consistency across app + backend + build config
After a bundle-id or account change these drift apart:
- iOS `bundleIdentifier` and Android `package` in `app.json`/`app.config`.
- The backend's expected Apple audience (for Sign in with Apple token validation).
- The `ascAppId` / app target in `eas.json` submit profile.
- **Finding** if the Apple audience the backend checks ≠ the shipping bundle id.

### 5. Committed secrets
Scan tracked files (especially `*.yaml`, `*.yml`, `*.env*`, CI config) for live
secrets: API keys, DB passwords, signing keys, `*_SECRET`, `*_KEY` with real
values. A secret that should come from the dashboard must be `sync: false` /
referenced, not inlined. **Finding** for any real secret in a tracked file.

### 6. Build-config sanity
Quick wins that cause App Store/Play rejections or wrong-target builds:
- App `version` set and intentional; `autoIncrement` (or build number bump) on for
  production so resubmits don't collide.
- iOS app icon is **opaque** (no alpha channel) — transparent icons are auto-rejected.
- Declared OS permissions are actually used by the code; an unused permission
  (e.g. background location declared but only foreground used) draws rejections.

## Phase 2 — Live checks (network; needs the prod base URL)

Only run these once you have the production base URL. They catch what static
analysis can't: a server that's down, a database that's empty, an account that
doesn't exist anymore.

### 7. Backend + database health
Hit the health endpoint (commonly `/health` or `/api/health`). Confirm it returns
OK **and** that any DB-status field reports up. A migration that half-applied, or a
DB connection string that wasn't updated, shows here.

### 8. Realtime/socket reachability (if the app uses sockets)
Hit the socket.io handshake (`/socket.io/?EIO=4&transport=polling`) or the relevant
realtime endpoint on the **same host the app's socket client now points at** (per
check #2). A 200 with a session id means the path is alive. This is the live
counterpart to the stale-URL static check.

### 9. App Store / Play reviewer demo account
If a store review demo account exists, **log in with it against the live server.**
After a database migration this account often lived only in the old DB and is gone —
which means the reviewer (and the user taking screenshots) gets "wrong credentials"
and the submission is rejected. Verify the exact credentials in the store metadata
actually authenticate. If missing, flag it and offer to recreate it.

### 10. Core screens won't be empty
For the few endpoints behind the app's primary screens (the ones a reviewer sees
first), confirm they return non-empty data on the live server. A fresh database
often has seeded reference data (lookup tables) but **no user-generated content**,
so the hero screen can be blank. Flag empty core feeds; offer to seed realistic
sample data (with the user's approval — writing to a live DB needs consent).

## Output format

Produce one report. Group findings by severity so the verdict is unambiguous:

```
# Pre-Deploy Audit — <app name> (<date>)

## 🔴 Blockers (fix before building)
- [check #] <what's wrong> — `file:line`
  Fix: <concrete change>

## 🟡 Warnings (likely fine, confirm)
- ...

## 🟢 Verified OK
- <check>: <evidence, e.g. "all backend URLs derive from PROD_URL (Render)">

## Verdict: GO / NO-GO
<one line. NO-GO if any 🔴. If GO, state what's safe to build.>
```

Rules that keep the report trustworthy:
- Every blocker/warning cites a real `file:line`. No vague "you might want to check…".
- Prefer evidence over assertion: show the line, then the fix.
- Don't invent findings to look thorough. "🟢 Verified OK" with evidence is a
  valid and valuable result — a clean audit is the goal, not a long list.
- A live-check finding (server down, account missing, empty feed) is usually a
  🔴 because the reviewer will hit it immediately.

## Adapt to the stack in front of you

These checks describe the common Expo/RN + Node shape, but apply the *intent*, not
the letter. If the app is Flutter, or the backend is Python, or there's no socket
layer, skip what doesn't apply and translate the rest (storage-key check → wherever
the token is persisted; socket check → whatever realtime transport exists). The
durable idea is: **after infra moves, code keeps old assumptions — hunt them down
before they cost a release cycle.**
