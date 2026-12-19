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
  Mig -->|"Signed webhook"| Admin
  Mig -->|"JMAP import"| Stalwart["Stalwart Mail Server"]

  Mail -->|"Authenticated service APIs"| Admin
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
- **Security Boundary:** Sensitive organization, credential, billing, compliance, and MFA records deny all client SDK access (`default-deny`) and are mutated exclusively by verified server-side actions.

### 3. `revletmail` (`https://mail.revlet.me`)
- **Purpose:** Fast JMAP webmail client, shared inbox triage UI, OAuth 2.1 authorization server, and Streamable HTTP Remote Mail MCP endpoint (`https://mail.revlet.me/api/mcp`).
- **Integration:** Verifies live session status, directory lookups, MFA state, and MCP policy against the Admin Center over authenticated service-to-service channels while reading and writing mail via JMAP and Cloudflare R2.

### 4. `revlet-migrator`
- **Purpose:** Dedicated background worker processing queued mailbox imports from Google Workspace, Microsoft Graph, IMAP, MBOX, and EML archives.
- **Safety Controls:** Enforces SSRF guards against private/metadata IPs, rejects `.pst` files, caps archive uploads at `50 MiB`, imports messages idempotently via JMAP, and reports progress over HMAC-signed, replay-protected webhooks.

### 5. `revletmail-mcp` ([`github.com/codexshivam/revletmail-mcp`](https://github.com/codexshivam/revletmail-mcp))
- **Purpose:** Zero-dependency local `stdio` bridge (`@revlet/mail-mcp`) and client plugin manifests for desktop/IDE AI tools that prefer `stdio` over direct Streamable HTTP.
- **Safety Controls:** Rejects HTTP redirects and refuses to forward bearer tokens to any origin other than `https://mail.revlet.me` (or loopback HTTP during local development).
