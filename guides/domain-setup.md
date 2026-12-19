# Custom Domain & Mail Authentication Setup

> Official guide synced from **[revlet.me/docs/domain-setup/](https://revlet.me/docs/domain-setup/)** (canonical source).

Connect your custom domain in Revlet Admin Center and publish MX, SPF, 2048-bit DKIM, and DMARC records for primary-inbox delivery.

- **Category:** Getting Started
- **Canonical Guide:** [https://revlet.me/docs/domain-setup/](https://revlet.me/docs/domain-setup/)

---

## How domain onboarding works

Revlet does not replace your DNS host. Instead, you create an organization in Revlet Admin Center (app.revlet.me), open /services/email/domains, add your domain (for example, yourcompany.com), and copy the exact DNS records shown for your workspace.

Once your records are published and verified green in Admin Center, you can immediately provision mailboxes, Shared Inboxes, and Group Mails and sign in at mail.revlet.me.

## Required DNS records

Publish all four record groups at your DNS provider. Always copy the exact hostnames and values displayed inside Revlet Admin Center because DKIM selectors and verification tokens are unique to your domain.

- Only one SPF TXT record is allowed per domain root. If you already send from a CRM or newsletter tool, combine both includes inside a single v=spf1 ... ~all record.
- Keep existing MX records live until you finish copying historical email with Revlet Migrator.
- DMARC policy p=quarantine or p=reject is strongly recommended after confirming SPF and DKIM pass on test emails.

## Provider-specific tips (Cloudflare, Route 53, GoDaddy, Namecheap)

Most failed verifications come from proxy settings or double-appended domain names at the DNS registrar.

## Verify delivery & launch mailboxes

Click Verify in Revlet Admin Center (/services/email/domains). Most records propagate within 5 to 30 minutes, though some registrars take up to 24 hours.

After all checks show Verified, create user mailboxes, set up Shared Inboxes or Group Mails, send a test email to an external Gmail or Outlook account, and inspect the message headers to confirm SPF=pass, DKIM=pass, and DMARC=pass.

- Check MX priority: remove lower-priority legacy MX records only after Revlet Migrator completes historical sync.
- Test inbound and outbound mail before notifying your team to switch passwords or mail clients.
- Have everyone enroll a WebAuthn passkey or TOTP authenticator app at first sign-in on mail.revlet.me.

## Troubleshooting DNS verification

If a record stays Pending after 30 minutes, check the most common issues below before contacting support.
