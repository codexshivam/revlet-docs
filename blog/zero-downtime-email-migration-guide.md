# Zero-Downtime Email Migration to RevletMail

Moving an organization's email should never cause bounced messages or missing threads. **Revlet Migrator** ([revlet.me/migrate/](https://revlet.me/migrate/)) imports existing mail directly into RevletMail via JMAP while your old provider continues delivering until you cut over MX records.

---

## Supported Sources

| Source | Method | Notes |
| :--- | :--- | :--- |
| **Google Workspace / Gmail** | Google API connector | Preserves threads, labels, and attachments |
| **Microsoft 365 / Exchange Online** | Microsoft Graph connector | Server-to-server mailbox import |
| **Standard IMAP Servers** | IMAP connector | Works with cPanel, Zoho, Fastmail, Dovecot, and custom servers (SSRF-guarded) |
| **MBOX & EML Archives** | Direct archive upload | **`.pst` files are rejected**; maximum upload size is **`50 MiB`** |

---

## Recommended Zero-Downtime Cutover Sequence

1. **Verify domain & create mailboxes** inside [Revlet Admin Center](https://app.revlet.me) (`/services/email/domains`) before changing MX records.
2. **Publish SPF, 2048-bit DKIM, and DMARC** at your DNS registrar so outbound mail is authenticated from day one.
3. **Run initial import** via Revlet Migrator while your legacy MX still receives live traffic.
4. **Lower DNS TTL and switch MX to `mx.revlet.me`**, then run a final incremental catch-up pass to pick up any messages delivered during propagation.

Full step-by-step instructions: [revlet.me/docs/zero-downtime-migration/](https://revlet.me/docs/zero-downtime-migration/).
