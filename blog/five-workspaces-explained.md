# How Revlet's Five Workspaces Work Together

Unlike monolithic email apps where marketing, admin, webmail, migrations, and AI tooling share one blast radius, Revlet isolates responsibilities across **five focused workspaces**.

---

## 1. `revlet-website` — Public Hub & Trust Center (`revlet.me`)
Static-exported Next.js 16 site hosted on Cloudflare Workers Static Assets. Serves product pages, 7 setup guides (`/docs/`), the Trust Center (`/trust/`), Security Whitepaper (`/security-whitepaper/`), legal policies, and Brand Assets (`/branding/`). Zero runtime origin servers keeps edge latency minimal and eliminates server-side attack surface on public pages.

## 2. `revlet` — Multi-Tenant Admin Center (`app.revlet.me`)
Next.js 15 control plane backed by Firebase Authentication, Cloud Firestore (`asia-south1`), and Firebase Storage. Organizations manage domain DNS verification, mailboxes, shared inboxes, RBAC permissions, hardware passkeys, billing entitlements, compliance holds, migration launches, and Mail MCP policy (`Draft-Only`, `Allow All`, or `Disabled`).

## 3. `revletmail` — JMAP Webmail, OAuth 2.1 & Mail MCP (`mail.revlet.me`)
Next.js 15 webmail client speaking JMAP directly to Stalwart Mail Server with Cloudflare R2 attachment storage. Hosts the OAuth 2.1 authorization server (with `S256` PKCE and rotating refresh tokens) and the remote Streamable HTTP endpoint at `https://mail.revlet.me/api/mcp`. Every session and policy check validates against the Admin Center.

## 4. `revlet-migrator` — Background Email Import Worker
Dedicated TypeScript worker consuming queued migration batches via Upstash Redis and importing idempotently via JMAP. Supports Google Workspace, Microsoft Graph, IMAP, MBOX, and EML—while enforcing SSRF network guards, rejecting `.pst` files, and capping uploaded archives at `50 MiB`.

## 5. `revletmail-mcp` — Optional Local Stdio Bridge (`@revlet/mail-mcp`)
Open-source bridge ([github.com/codexshivam/revletmail-mcp](https://github.com/codexshivam/revletmail-mcp)) for desktop or IDE AI clients that require local `stdio` transport instead of remote Streamable HTTP. Rejects redirects and refuses to forward credentials outside `https://mail.revlet.me` (or loopback HTTP during local development).

---

Learn more in [Five-Workspace Architecture](../architecture/five-workspaces.md) and [Technology & Tools Directory](../technology-and-tools.md).
