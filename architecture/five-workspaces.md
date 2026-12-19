# Five-Workspace Architecture

Revlet separates public marketing, tenant administration, webmail delivery, background migration, and local MCP tooling into five independent repositories with strict trust boundaries.

---

## System Topology

```mermaid
flowchart LR
  User["Customer / Admin"] --> Web["revlet-website (revlet.me)<br/>Cloudflare Static Assets"]
  User --> Admin["revlet (app.revlet.me)<br/>Admin Center · Next.js 15"]
  User --> Mail["revletmail (mail.revlet.me)<br/>Webmail & MCP · Next.js 15"]

  Admin -->|"Firebase Auth & Firestore"| FB[("Firestore + Storage<br/>asia-south1")]
  Admin -->|"Queue jobs"| Redis[("Upstash Redis")]
  Redis --> Mig["revlet-migrator<br/>ECS / Docker Worker"]
  Mig -->|"Signed callback"| Admin
  Mig -->|"JMAP import"| Stalwart["Stalwart Mail Server<br/>AWS EC2 Mumbai"]

  Mail -->|"/api/mail/v1/* (session, policy, directory)"| Admin
  Mail -->|"JMAP + R2 blobs"| Stalwart
  Stalwart -->|"Outbound"| SES["Amazon SES (ap-south-1)"]

  AI["AI Clients (Claude / Cursor / ChatGPT)"] -->|"OAuth 2.1 / Bearer"| Mail
  AI -->|"Optional stdio"| Bridge["revletmail-mcp (@revlet/mail-mcp)"]
  Bridge -->|"HTTPS origin-locked"| Mail
```

---

## Workspace Breakdown

### 1. `revlet-website` (`https://revlet.me`)
- **Purpose:** Public product site, 7 setup guides (`/docs/`), Trust Center (`/trust/`), Security Whitepaper (`/security-whitepaper/`), legal policies, and Brand Assets (`/branding/`).
- **Design Choice:** Pure Next.js 16 static export on Cloudflare Workers Static Assets with zero runtime origin servers, delivering sub-second loads and `100/100/100/100` Lighthouse scores.

### 2. `revlet` (`https://app.revlet.me`)
- **Purpose:** Multi-tenant organization control plane. Manages domain DNS verification (`/services/email/domains`), mailboxes, shared inboxes, groups, RBAC roles, passkeys/TOTP MFA, outbound DLP, Legal Holds, billing entitlements, migration batches, and Mail MCP policy (`Draft-Only` default, `Allow All`, or `Disabled`).
- **Security Boundary:** Sensitive Firestore subcollections (`secrets`, `mail*`, `billingPrivate`, `migrationBatches`, `privateMfa`, `mcpTokens`) deny all client SDK access (`allow read, write: if false;`) and are mutated exclusively by verified Server Actions and internal APIs.

### 3. `revletmail` (`https://mail.revlet.me`)
- **Purpose:** Fast JMAP webmail client, shared inbox triage UI, OAuth 2.1 authorization server, and Streamable HTTP Remote Mail MCP endpoint (`https://mail.revlet.me/api/mcp`).
- **Integration:** Delegates live session revocation, directory lookups, MFA checks, and MCP policy enforcement to `revlet` over authenticated `/api/mail/v1/` calls, while reading/writing mail directly via Stalwart JMAP and Cloudflare R2.

### 4. `revlet-migrator`
- **Purpose:** Dedicated background worker processing queued mailbox imports from Google Workspace, Microsoft Graph, IMAP, MBOX, and EML archives.
- **Safety Controls:** Enforces SSRF guards against private/metadata IPs, rejects `.pst` files, caps archive uploads at `50 MiB`, imports messages idempotently into Stalwart via JMAP, and reports status to `revlet` over HMAC-signed callbacks (`/api/migrations/worker-callback`).

### 5. `revletmail-mcp` ([`github.com/codexshivam/revletmail-mcp`](https://github.com/codexshivam/revletmail-mcp))
- **Purpose:** Zero-dependency local `stdio` bridge (`@revlet/mail-mcp`) and client plugin manifests for desktop/IDE AI tools that prefer `stdio` over direct Streamable HTTP.
- **Safety Controls:** Rejects HTTP redirects and refuses to forward bearer tokens to any origin other than `https://mail.revlet.me` (or loopback HTTP during local development).
