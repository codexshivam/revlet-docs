# Troubleshooting & Error Resolution Guide (Revlet, RevletMail & Migrator)

> Official guide synced with **[revlet.me/docs/troubleshooting-and-errors/](https://revlet.me/docs/troubleshooting-and-errors/)** (canonical source).

Use this reference to diagnose and resolve domain verification errors, admin access/MFA blocks, external mail client port issues, Mail MCP errors, and Revlet Migrator import failures.

---

## Diagnostic Flow

```mermaid
flowchart TD
  Start["Issue Reported"] --> Area{"Which Surface?"}
  Area -->|"Domain / Admin / Billing"| Admin["Revlet Admin Center<br/>app.revlet.me"]
  Area -->|"Webmail / IMAP / SMTP / MCP"| Mail["RevletMail<br/>mail.revlet.me"]
  Area -->|"Import / Archive / Sync"| Mig["Revlet Migrator<br/>app.revlet.me/migrations"]

  Admin --> A1["Check /services/email/domains DNS & Step-Up MFA"]
  Mail --> M1["Check Implicit TLS (993/995/465), App Password, or MCP Policy"]
  Mig --> G1["Check Archive Format (No .pst), 50 MiB Cap, or Connector Auth"]
```

---

## Retention & Limit Reference Chart

```mermaid
xychart-beta
  title "Key Platform Retention & Timeout Windows (Days)"
  x-axis ["Trash/Spam Auto-Purge", "Deleted Mailbox Recovery", "MCP OAuth Refresh Max", "DLP Quarantine", "Default MCP Token", "SIEM Audit Logs"]
  y-axis "Days" 0 --> 380
  bar [14, 14, 30, 90, 90, 365]
```

---

## 1. Revlet Admin Center (`app.revlet.me`) Errors

| Error / Symptom | Root Cause | Resolution |
| :--- | :--- | :--- |
| **Domain DNS verification fails / stays Pending** | MX, SPF, 2048-bit DKIM, or DMARC records are missing, proxied, or still propagating at your registrar. | Publish exact records at your DNS provider (Cloudflare, Route 53, Namecheap, etc.), set any CNAME/MX records to DNS-only (unproxied), and re-check under `/services/email/domains`. *(Note: Revlet does not host a standalone DNS zone manager.)* |
| **Step-up verification required / expired** | Sensitive operations (migrations, credential resets, MCP policy changes) require a fresh **5-minute** step-up MFA confirmation. | Complete the WebAuthn passkey or TOTP prompt again and retry within 5 minutes. |
| **Cannot accept organization invite** | Invitation requires a matching, verified email address (`email_verified`) and an active (non-suspended) member state. | Verify your primary email address first, sign in with the exact invited address, or ask an org admin to re-issue the invite. |
| **Plan / send limit reached** | Monthly send allowance or rolling **24-hour recipient limit** for your organization's Standard or Pro plan was reached. | Wait for the rolling 24-hour window to reset or upgrade your organization plan in Billing. |
| **Wrong currency shown (INR vs USD)** | INR billing applies exclusively in **India**; **USD** applies globally (including Nepal). | Confirm billing region/country settings; global teams are billed in USD. |

---

## 2. RevletMail (`mail.revlet.me`) & External Client Errors

| Error / Symptom | Root Cause | Resolution |
| :--- | :--- | :--- |
| **IMAP / POP3 / SMTP connection timeout or TLS handshake failure** | Client is using plaintext/STARTTLS ports (`143`, `110`, `25`, `587`), which are disabled. | Set host to **`mx.revlet.me`** and enforce **Implicit TLS (`SSL/TLS`)**: **IMAP `993`**, **POP3 `995`**, **SMTP `465`**. |
| **Authentication rejected in Apple Mail / Outlook / Thunderbird** | Regular workspace password or MFA-enabled password used instead of a scoped App Password. | Create a dedicated App Password in RevletMail Settings and use your full custom-domain email address as the username. |
| **Cannot reply from a Shared Inbox (`@company.com`)** | Your delegation role is `READ_ONLY`. | Ask an org admin to upgrade your shared-inbox delegation to **`SEND_AS`** or **`FULL_ACCESS`**. |
| **Outbound email held in Quarantine or blocked** | Message matched an active outbound DLP or transport rule. | Open Quarantine review (retained **90 days**, or indefinitely if a **Legal Hold** applies) to inspect, release, or adjust rules. |
| **Deleted mailbox or message missing** | Deleted mailboxes stay recoverable for **14 days**; Spam/Trash auto-purges after **14 days** unless under Legal Hold. | Restore deleted mailboxes within 14 days from Admin Center; enable Legal Holds on regulated accounts to block purges. |
| **Mail MCP `401` / `403` / `405` / `413` / `429`** | Expired token, `Draft-Only`/`Disabled` org policy, opening `/api/mcp` in a browser (`GET` = `405`), body `> 128 KiB`, or rate limit hit (`60/min` token). | Connect via MCP Streamable HTTP `POST` or `@revlet/mail-mcp` stdio, grant required scopes, and check `revletmail://quota`. |

---

## 3. Revlet Migrator (`app.revlet.me/migrations`) Errors

| Exact Error / Symptom | Root Cause | Resolution |
| :--- | :--- | :--- |
| **`PST archives (.pst) are not supported. Please export your mailbox to .mbox or .eml format.`** | Uploaded file has a `.pst` extension or Outlook PST header. | Export mail from Outlook to `.mbox` or `.eml` (for example via Thunderbird or Apple Mail) and upload again. |
| **`Archive message exceeds maximum allowed size` / upload rejected** | Archive upload exceeds the **`50 MiB`** cap or contains an oversized single message. | Split large `.mbox` exports into batches under `50 MiB` each or connect via IMAP / Google / Microsoft Graph API. |
| **`Archive contained no valid email messages.`** | Corrupt archive, empty `.mbox`, or unsupported ZIP structure. | Verify valid RFC 5322 `.eml` files or `From ` mbox separators before re-uploading. |
| **`Only standard IMAP ports 993 (TLS) and 143 (STARTTLS) are permitted.`** | Custom/non-standard IMAP port entered. | Configure your source IMAP server on port `993` (preferred) or `143`. |
| **`Local or internal hostnames are not allowed.`** | SSRF protection blocked loopback (`127.0.0.1`), RFC 1918 private IPs, or cloud metadata addresses. | Use a publicly resolvable FQDN for your source IMAP server. |
| **`Gmail account mismatch.`** | Authenticated Google profile does not match the target migration `sourceEmail`. | Confirm Domain-Wide Delegation (DWD) impersonation matches the exact source Google Workspace address. |
| **Google DWD / Microsoft 365 Entra ID token or `403` error** | Missing or incomplete Service Account JSON (`gmail.readonly`) or Entra ID `Mail.Read` application permissions. | Re-verify Google Workspace DWD scopes or Microsoft Entra app consent before retrying the batch. |
