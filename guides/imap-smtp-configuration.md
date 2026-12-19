# External Mail Clients: IMAP, POP3 & SMTP Setup

> Official guide synced from **[revlet.me/docs/imap-smtp-configuration/](https://revlet.me/docs/imap-smtp-configuration/)** (canonical source).

Connect Apple Mail, Outlook, Thunderbird, iOS, and Android to mx.revlet.me over Implicit TLS (993/995/465) with revocable MFA device keys.

- **Category:** Clients & AI
- **Canonical Guide:** [https://revlet.me/docs/imap-smtp-configuration/](https://revlet.me/docs/imap-smtp-configuration/)

---

## Implicit-TLS connection settings

Use the exact hostname, ports, and encryption mode below in any desktop or mobile mail app. Every outbound message sent via SMTP port 465 passes through the exact same DLP rules, transport disclaimers, and quota checks as webmail.

- Do not use ports 110, 143, or 587 — they are disabled to prevent plaintext or downgrade attacks.
- Username is always your full email address (for example, alex@yourcompany.com).
- Use IMAP (not POP3) if you read email on more than one device so read state, folders, and sent mail stay synced.

## Generate an MFA device key

Your primary account password is rejected by IMAP, POP3, and SMTP by design so third-party apps never store it. Instead, create a dedicated, revocable MFA device key for each device.

- 1. Sign in to RevletMail at mail.revlet.me and open Settings → Security → Device Keys (app passwords).
- 2. Complete multi-factor / step-up verification when prompted.
- 3. Name the key after the exact device and client (for example, 'MacBook Pro — Apple Mail' or 'iPhone — Mail').
- 4. Copy the generated key immediately — it is shown once and never stored in plaintext.
- 5. Paste it as the password for both incoming (IMAP/POP3) and outgoing (SMTP) servers in your mail app.

## Quick setup by mail app

Choose Manual / Other IMAP setup when your mail client does not auto-discover RevletMail.

## Lost device revocation & troubleshooting

If a phone or laptop is lost, revoke only that device's key in RevletMail Settings — all other devices stay signed in. When an employee leaves, suspending their user in Revlet Admin Center terminates active IMAP and POP3 sessions automatically.
