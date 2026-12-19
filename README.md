<p align="center">
  <img src="assets/revlet-opengraph-banner-1200x630.png" alt="RevletMail — Email Service from Revlet" width="760" />
</p>

<h1 align="center">Revlet Platform — Public Documentation &amp; Trust Center</h1>

<p align="center">
  <strong>Business Email Service · Custom-Domain Webmail · Draft-Only Mail MCP · Zero-Downtime Migration</strong>
</p>

<p align="center">
  <a href="https://revlet.me">Website</a> ·
  <a href="https://app.revlet.me">Admin Center</a> ·
  <a href="https://mail.revlet.me">RevletMail</a> ·
  <a href="https://revlet.me/docs/">Setup Guides</a> ·
  <a href="https://revlet.me/trust/">Trust Center</a> ·
  <a href="https://revlet.me/branding/">Brand Assets</a>
</p>

---

## About Revlet

**Revlet** is a business email platform built for organizations that want calm, predictable domain email operations, modern shared inboxes, compliance tooling, and human-supervised AI assistance.

- **Founded:** December 2026
- **Founder:** Shivam Yadav
- **Contact:** `hello@revlet.me`
- **Official Profiles:** [LinkedIn](https://www.linkedin.com/company/revletme) · [X](https://x.com/revletme) · [Facebook](https://www.facebook.com/revletplatform) · [Instagram](https://www.instagram.com/revlet.me)
- **Licensing:** Core Revlet applications are commercial closed-source software. The [`@revlet/mail-mcp`](https://github.com/codexshivam/revletmail-mcp) local stdio bridge and client plugins are published openly for integration and verification.

---

## The Five Workspaces

Revlet is organized into five focused workspaces covering public documentation, administration, webmail, background migration, and AI tooling:

| Workspace | Surface / Role | Primary Stack | Licensing |
| :--- | :--- | :--- | :--- |
| **`revlet-website`** | Public site, product guides, Trust Center, legal mirrors, and brand portal (`https://revlet.me`) | Next.js 16 (Static Export), Cloudflare Workers Static Assets | Closed-source |
| **`revlet`** | Multi-tenant Admin Center for organizations, domain verification, mailboxes, RBAC, billing, and MCP policy (`https://app.revlet.me`) | Next.js 15, React 19, TypeScript, Firebase Auth, Firestore, Firebase Storage, AWS Amplify | Closed-source |
| **`revletmail`** | Custom-domain JMAP webmail, shared inboxes, OAuth 2.1, and Remote Mail MCP (`https://mail.revlet.me`) | Next.js 15, React 19, Stalwart Mail Server (JMAP), Cloudflare R2, AWS Amplify | Closed-source |
| **`revlet-migrator`** | Background queue worker importing mail from Google Workspace, Microsoft Graph, IMAP, MBOX, and EML | TypeScript, Node.js, Upstash Redis, Stalwart JMAP, Docker / AWS ECS | Closed-source |
| **`revletmail-mcp`** | Optional local `stdio` bridge (`@revlet/mail-mcp`), client plugins, and reviewer verification suite | Node.js ESM (`>=22`), MCP SDK, [GitHub](https://github.com/codexshivam/revletmail-mcp) | Open bridge (Apache-2.0) |

For how these workspaces communicate in production, see [Five-Workspace Architecture](architecture/five-workspaces.md).

---

## Documentation Index

### Technology & Architecture
- [Technology, Protocols & Tools Directory](technology-and-tools.md) — Complete inventory of frameworks, mail transport protocols, cloud providers, cryptography, and security tooling used across Revlet.
- [Five-Workspace Architecture](architecture/five-workspaces.md) — System boundaries, data flows, and service-to-service responsibilities.

### Security & Trust
- [Security Whitepaper](security/security-whitepaper.md) — Engineering specification covering authentication, MFA/passkeys, multi-tenant isolation, AES-256-GCM/HKDF cryptography, email security, and incident response.
- [Trust & Compliance Overview](security/trust-and-compliance.md) — Customer summary of Implicit TLS enforcement, Draft-Only Mail MCP defaults, Legal Holds, eDiscovery exports, DLP Quarantine, and SIEM audit trails.
- [Security Vulnerability Disclosure](SECURITY.md) — Coordinated disclosure policy (`hello@revlet.me`).

### Privacy, Data Governance & Policies
- [Data Map](governance/data-map.md) — Sub-processors, data categories, and storage regions.
- [Data Processing Agreement (DPA)](governance/data-processing-agreement.md)
- [Data Retention Schedule](governance/data-retention-schedule.md)
- [Breach Response Policy](governance/breach-response.md)
- [Privacy Policy](governance/privacy-policy.md) · [Terms of Services](governance/terms-of-service.md) · [Cookie Policy](governance/cookie-policy.md) · [Refund Policy](governance/refund-policy.md)

### Setup & Integration Guides
- [Custom Domain & Mail Authentication Setup](guides/domain-setup.md) ([canonical](https://revlet.me/docs/domain-setup/))
- [External Mail Clients: IMAP, POP3 & SMTP Setup](guides/imap-smtp-configuration.md) ([canonical](https://revlet.me/docs/imap-smtp-configuration/))
- [Shared Inboxes & Accountable Team Delegation](guides/shared-inboxes.md) ([canonical](https://revlet.me/docs/shared-inboxes/))
- [Group Mails & Moderated Distribution Lists](guides/group-mails.md) ([canonical](https://revlet.me/docs/group-mails/))
- [Draft-Only Mail MCP Integration Guide](guides/mail-mcp.md) ([canonical](https://revlet.me/docs/mail-mcp/))
- [Zero-Downtime Migration with Revlet Migrator](guides/zero-downtime-migration.md) ([canonical](https://revlet.me/docs/zero-downtime-migration/))
- [Compliance Tools, Legal Holds, eDiscovery & SIEM](guides/compliance-and-legal-holds.md) ([canonical](https://revlet.me/docs/compliance-and-legal-holds/))
- [Troubleshooting & Error Resolution Guide](guides/troubleshooting-and-errors.md) ([canonical](https://revlet.me/docs/troubleshooting-and-errors/))

### Product & Engineering Articles
- [What Is Revlet? Business Email, Shared Inboxes & Mail MCP Explained](blog/what-is-revlet-business-email.md)
- [How Revlet's Five Workspaces Work Together](blog/five-workspaces-explained.md)
- [Draft-Only Mail MCP: Connecting AI Assistants to Business Email Safely](blog/draft-only-mail-mcp-for-ai-assistants.md)
- [Zero-Downtime Email Migration to RevletMail](blog/zero-downtime-email-migration-guide.md)
- [Email Authentication & Implicit TLS on RevletMail](blog/email-authentication-spf-dkim-dmarc-revlet.md)
- [Brand Identity & Guidelines](brand/branding-overview.md) — Sovereign Obsidian palette, `Plus Jakarta Sans` typography, and official links to [revlet.me/branding/](https://revlet.me/branding/).
- **Live Step-by-Step Guides:** [revlet.me/docs/](https://revlet.me/docs/) (Domain Setup, IMAP/SMTP Configuration, Shared Inboxes, Group Mails, Compliance & Legal Holds, Zero-Downtime Migration, Mail MCP).
