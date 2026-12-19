# Shared Inboxes & Accountable Team Delegation

> Official guide synced from **[revlet.me/docs/shared-inboxes/](https://revlet.me/docs/shared-inboxes/)** (canonical source).

Configure support@, sales@, and billing@ Shared Inboxes with thread ownership, internal notes, live collision guard, and zero shared passwords.

- **Category:** Team Mail
- **Canonical Guide:** [https://revlet.me/docs/shared-inboxes/](https://revlet.me/docs/shared-inboxes/)

---

## Create a Shared Inbox

Shared Inboxes replace shared passwords on team addresses such as support@, sales@, billing@, and legal@. Open Revlet Admin Center (/services/email/shared-inboxes), create the shared address, and delegate individual members with the smallest role they need.

Every authorized teammate signs in with their own personal credentials, WebAuthn passkey, or TOTP authenticator app and switches into the shared queue directly from their RevletMail sidebar.

## Delegation roles & permissions

Revlet enforces three exact delegation roles across webmail, synced folders, and Mail MCP. Assign permissions per member and revoke them instantly when responsibilities change.

- Tip: Replying to an existing thread requires reading the parent message, so agents handling support queues should hold FULL_ACCESS.
- SEND_AS is useful for automated or executive workflows that only compose outbound notices without reading incoming mail.

## Ownership, internal notes & collision guard

Every Shared Inbox includes built-in coordination features so teammates never send conflicting replies or lose track of customer escalations.

- 1-Click Ownership: Claim or reassign a conversation so everyone knows who is responsible for the next reply.
- Internal Notes: Post private yellow team notes directly beside the customer thread — never exposed to external recipients.
- Live Collision Guard: Presence indicators warn you when another teammate is currently viewing or drafting a reply on the same thread.
- Synced Sent Folder: Replies from support@ appear in the shared Sent view for the entire team immediately.
- Cryptographic Attribution: Outbound mail displays From: support@yourcompany.com while audit logs record the exact authenticated teammate.

## Common questions & troubleshooting

Check these quick items when setting up your first team queue.
