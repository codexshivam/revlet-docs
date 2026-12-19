# What Is Revlet? Business Email, Shared Inboxes & Mail MCP Explained

**Revlet** ([revlet.me](https://revlet.me)) is a commercial business email service founded in **December 2026** by **Shivam Yadav**. It gives organizations custom-domain email, shared team inboxes, moderated distribution lists, compliance tooling, and supervised AI drafting—without forcing teams into bloated office suites.

---

## Core Products in the Revlet Platform

| Product | URL | What It Does |
| :--- | :--- | :--- |
| **Revlet Admin Center** | [app.revlet.me](https://app.revlet.me) | Organization administration: domain verification, mailboxes, shared inboxes, groups, passkey/TOTP MFA, DLP, Legal Holds, billing, migrations, and MCP policy |
| **RevletMail** | [mail.revlet.me](https://mail.revlet.me) | Fast JMAP webmail client with shared inbox queues and encrypted IMAP/POP3/SMTP support (`mx.revlet.me`) |
| **Mail MCP** | `https://mail.revlet.me/api/mcp` | Remote Streamable HTTP Model Context Protocol server (`Draft-Only` default) plus the optional `@revlet/mail-mcp` local stdio bridge |
| **Revlet Migrator** | [app.revlet.me/migrations](https://app.revlet.me/migrations) | Background queue worker importing from Google Workspace, Microsoft Graph, IMAP, MBOX, and EML |

---

## Key Capabilities & Guarantees

- **Per-Organization Plans:** Standard and Pro plans are billed per organization, with distinct monthly send allowances and rolling 24-hour recipient limits ([revlet.me/pricing/](https://revlet.me/pricing/)).
- **Implicit TLS Everywhere:** External clients connect exclusively over encrypted ports on `mx.revlet.me` (**IMAP `993`**, **POP3 `995`**, **SMTP `465`**); plaintext ports are disabled.
- **Draft-Only AI Default:** Mail MCP defaults to `Draft-Only` so AI assistants like Claude or Cursor can summarize threads and prepare replies without sending or permanently deleting messages.
- **Built-In Compliance (Pro):** Purge-blocking Legal Holds, header-intact eDiscovery exports, outbound DLP with 90-day Quarantine, 365-day SIEM audit logs, and a 14-day mailbox recovery window.

---

## Frequently Asked Questions

**Does Revlet manage my domain's DNS zone?**  
No. You publish MX, SPF, 2048-bit DKIM, and DMARC records with your existing DNS provider, and Revlet Admin Center verifies them automatically under `/services/email/domains`.

**Is Revlet open source?**  
No. Core Revlet applications are commercial closed-source software. Only the optional [`@revlet/mail-mcp`](https://github.com/codexshivam/revletmail-mcp) stdio bridge and client plugins are published openly for integration.

**How do I contact Revlet?**  
Email **`hello@revlet.me`** or visit [revlet.me/support/](https://revlet.me/support/).
