# Compliance Tools, Legal Holds, eDiscovery & SIEM

> Official guide synced from **[revlet.me/docs/compliance-and-legal-holds/](https://revlet.me/docs/compliance-and-legal-holds/)** (canonical source).

Use RevletMail Pro's built-in Legal Holds, header-intact eDiscovery exports, outbound DLP, 90-day Quarantine, and 365-day SIEM audit logs.

- **Category:** Governance
- **Canonical Guide:** [https://revlet.me/docs/compliance-and-legal-holds/](https://revlet.me/docs/compliance-and-legal-holds/)

```mermaid
xychart-beta
  title "Compliance & Retention Windows (Days)"
  x-axis ["Trash Auto-Purge", "Mailbox Recovery", "DLP Quarantine", "SIEM Audit Logs"]
  y-axis "Days" 0 --> 380
  bar [14, 14, 90, 365]
```

---

## What is included on Standard vs. Pro

Pricing is flat per organization — never per seat. Incoming email is never counted against your outbound send quotas.

## Native governance controls (RevletMail Pro)

Configure preservation, outbound scanning, and audit exports inside Revlet Admin Center (/services/email/compliance) without purchasing separate archiving add-ons.

- Blocked or quarantined outbound messages consume zero send quota because DLP runs before quota reservation.
- Uniform enforcement: the exact same DLP rules and disclaimers apply across mail.revlet.me, Apple Mail/Outlook/Thunderbird over SMTP 465, and Mail MCP.

## Roles, separation of duties & instant offboarding

Use least-privilege roles across up to 50 organizational units so IT help desks can reset passkeys without touching Legal Holds or billing.

- Owner / Super Admin: Full workspace, billing, domain, policy, and deletion controls.
- Security / Compliance Admin: Enforce passkeys, DLP rules, Mail MCP policy, Legal Holds, eDiscovery, and SIEM exports.
- Help Desk / Migration Admin: Manage assigned OUs, shared inbox assignments, device resets, and migration jobs without billing access.
- Instant Offboarding: Suspending a user in app.revlet.me revokes webmail sessions, Mail MCP tokens, shared inbox access, group memberships, and live IMAP/POP3 sessions while keeping mailbox data recoverable or under Legal Hold.

## Security docs, legal policies & DSAR requests

Review our complete technical architecture and synchronized policies, or send privacy/DSAR/security inquiries directly to hello@revlet.me.
