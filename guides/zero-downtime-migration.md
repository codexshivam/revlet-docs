# Zero-Downtime Migration with Revlet Migrator

> Official guide synced from **[revlet.me/docs/zero-downtime-migration/](https://revlet.me/docs/zero-downtime-migration/)** (canonical source).

Migrate mailboxes, folder trees, and attachments from Google Workspace, Microsoft 365, IMAP, or .mbox/.eml archives without missing a single email.

- **Category:** Getting Started
- **Canonical Guide:** [https://revlet.me/docs/zero-downtime-migration/](https://revlet.me/docs/zero-downtime-migration/)

```mermaid
flowchart LR
  S1["1. Verify Domain & Create Mailboxes"] --> S2["2. Publish SPF, DKIM & DMARC"]
  S2 --> S3["3. Run Initial JMAP Import (Old MX Live)"]
  S3 --> S4["4. Switch MX to mx.revlet.me"]
  S4 --> S5["5. Final Incremental Catch-Up"]
```

---

## Supported migration connectors

Launch and monitor migrations directly inside Revlet Admin Center at app.revlet.me/migrations. Credentials are encrypted with AES-256-GCM in the control plane and processed by stateless, auto-scaling migration workers.

- Unsupported format: Microsoft Outlook .pst files are rejected. Migrate directly from Microsoft 365 via Graph API or convert .pst archives to .mbox/.eml before uploading.
- Per-message archive limit: 50 MiB hard cap per individual email inside .mbox/.eml imports.

## Six-step zero-downtime cutover playbook

Follow this sequence for a weekend or live business-day switch with zero lost email.

- 1. Pre-flight: Verify your custom domain, SPF, 2048-bit DKIM, and DMARC in app.revlet.me/services/email/domains — keep your OLD MX records untouched for now.
- 2. Provision: Create every destination mailbox, alias, Shared Inbox, and Group Mail in Revlet Admin Center.
- 3. Map & launch historical sync: In app.revlet.me/migrations, connect your source provider, map each source mailbox to its destination RevletMail address, and start background streaming.
- 4. Verify progress: Wait for historical sync to complete and confirm message/folder counts and sample threads inside mail.revlet.me.
- 5. Cut over MX: Lower DNS TTL ahead of time if possible, replace old MX records with priority 10 → mx.revlet.me, and confirm live verification inside Admin Center.
- 6. Final delta & certificate: Run one final incremental delta pass to capture messages delivered during DNS propagation, download your Migration Completion Certificate, and revoke temporary source credentials.

## Migration tips & troubleshooting

Keep your previous mail host active (without canceling it) for 48–72 hours after switching MX so cached DNS lookups worldwide never bounce.
