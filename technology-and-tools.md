# Technology, Protocols & Tools Directory

A transparent inventory of the technologies, internet protocols, cloud infrastructure, cryptography, and developer tools powering the Revlet Platform across all five workspaces.

---

## 1. Web Applications & Frontend

| Technology | Used In | Role |
| :--- | :--- | :--- |
| **Next.js 16 (Static Export)** | `revlet-website` (`revlet.me`) | Pre-rendered static marketing site, documentation hub, and Trust Center |
| **Next.js 15 (App Router)** | `revlet` (`app.revlet.me`), `revletmail` (`mail.revlet.me`) | Server-rendered Admin Center and JMAP webmail applications |
| **React 19 & TypeScript 5** | `revlet-website`, `revlet`, `revletmail`, `revlet-migrator` | Component architecture and end-to-end static type safety |
| **Tailwind CSS & Radix UI** | `revlet`, `revletmail` | Accessible UI primitives and zero-chroma design system |
| **Zod** | `revlet`, `revletmail` | Strict runtime schema validation for Server Actions, APIs, and MCP tool arguments |
| **Plus Jakarta Sans** | All web surfaces & brand assets | Sole unified brand, UI, and documentation typeface (`400–800`) |

---

## 2. Email Transport, Storage & Filtering

| Technology / Protocol | Details | Role |
| :--- | :--- | :--- |
| **Stalwart Mail Server** | Self-hosted on AWS EC2 (`ap-south-1` / Mumbai) | Core JMAP, IMAP, POP3, and SMTP mailbox engine |
| **JMAP (RFC 8620 / 8621)** | JSON Meta Application Protocol | Fast stateless mailbox access, thread sync, and migrator import target |
| **Implicit TLS Clients** | `mx.revlet.me` — **IMAP `993`**, **POP3 `995`**, **SMTP `465`** | Encrypted external client connectivity (plaintext ports disabled) |
| **Amazon SES (`ap-south-1`)** | AWS Simple Email Service | High-deliverability outbound transactional & workspace mail relay |
| **Rspamd** | Inbound spam, phishing & policy engine | Inbound mail scoring and webhook quarantine routing |
| **SPF, 2048-bit DKIM, DMARC, MTA-STS** | DNS-verified at your registrar (`/services/email/domains`) | Domain authentication and transport-layer encryption enforcement |
| **Cloudflare R2** | S3-compatible object storage | Durable storage for email attachments and archive backups |

---

## 3. Identity, Cryptography & Access Control

| Technology / Standard | Used In | Role |
| :--- | :--- | :--- |
| **Firebase Authentication** | `revlet` (`app.revlet.me`) | Organization admin identity, scrypt password hashing, verified email claims |
| **WebAuthn Passkeys (`@simplewebauthn/server`)** | `revlet`, `revletmail` | Phishing-resistant hardware & platform passkey MFA |
| **TOTP MFA** | `revlet`, `revletmail` | Time-based one-time password authenticator support |
| **HKDF-SHA256 & HMAC-SHA256** | `revlet`, `revletmail`, `revlet-migrator` | Purpose-scoped step-up MFA tokens (`5m`), MFA sessions (`14d`), and signed worker callbacks |
| **AES-256-GCM** | `revlet`, `revletmail` | Authenticated encryption for webmail session cookies and stored secrets |
| **Cloudflare Turnstile** | `revlet`, `revletmail` | Privacy-preserving bot verification on signup and auth flows |

---

## 4. Data, Queues, Billing & Hosting

| Technology | Used In | Role |
| :--- | :--- | :--- |
| **Cloud Firestore (`asia-south1`)** | `revlet` | Multi-tenant organizations, teams, domains, audit logs, compliance & mail metadata |
| **Firebase Storage** | `revlet`, `revlet-migrator` | Tenant-isolated migration archive staging (`50 MiB` cap; `.pst` rejected) |
| **Upstash Redis** | `revlet`, `revletmail`, `revlet-migrator` | Migration job queueing, scheduled dispatch, and rate-limiting state |
| **Cloudflare Workers Static Assets** | `revlet-website` (`revlet.me`) | Edge delivery for static HTML, WebP/SVG brand assets, and security headers (`HSTS`, `COOP`, `XFO`) |
| **AWS Amplify** | `revlet`, `revletmail` | Managed Next.js SSR hosting in `ap-south-1` |
| **Docker & AWS ECS** | `revlet-migrator` | Containerized background worker execution |
| **RevenueCat & Paddle** | `revlet` | Per-organization subscription entitlements, seat caps, and webhook sync |

---

## 5. AI Integration & Migration Connectors

| Tool / Standard | Used In | Role |
| :--- | :--- | :--- |
| **Streamable HTTP Mail MCP** | `revletmail` (`https://mail.revlet.me/api/mcp`) | Remote Model Context Protocol endpoint for AI assistants |
| **OAuth 2.1 + PKCE (`S256`)** | `revletmail` | Dynamic client registration, scoped consent, and rotating refresh tokens |
| **`@revlet/mail-mcp`** | `revletmail-mcp` | Optional local `stdio` bridge (`npx -y @revlet/mail-mcp`) with origin-lock protection |
| **Google Workspace Connector** | `revlet-migrator` | Server-to-server Gmail & label import |
| **Microsoft Graph Connector** | `revlet-migrator` | Microsoft 365 mailbox import |
| **IMAP / MBOX / EML Connectors** | `revlet-migrator` | Standards-based mailbox & archive imports (SSRF-guarded; `.pst` rejected) |

---

## 6. Security, Verification & Quality Standards

| Standard / Tool | Scope | Purpose |
| :--- | :--- | :--- |
| **OWASP ASVS 5.0 / API Top 10 / LLM-MCP Top 10** | Platform-wide security reviews | Tenant isolation, fail-closed authz, prompt-injection & scope boundaries |
| **NIST SSDF (SP 800-218)** | Release pipeline | Pre-flight typecheck, lint, test, audit, and SHA-256 checksum verification |
| **Gitleaks & `npm audit`** | All 5 workspaces | Scoped secret detection and dependency vulnerability gating |
| **Lighthouse / PageSpeed Insights** | `revlet.me` | Continuous `100` Perf / `100` A11y / `100` Best Practices / `100` SEO / `3/3` Agentic Browsing verification |
