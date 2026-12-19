# Revlet — Data Map

Data categories → Firestore collection / external processor → region → retention.

## Personal Data (Firebase Auth / Firestore)

| Category | Collection / Store | Processor | Region | Retention | Notes |
|----------|-------------------|-----------|--------|-----------|-------|
| Auth identity (UID, email, phone, photo) | Firebase Auth | Google Cloud / Firebase | Google global infrastructure (not region-selectable) | Until account deletion | Removed on account deletion |
| User profile (displayName, theme, timezone, locale) | User profile record (server-managed) | Firestore (GCP) | asia-south1 | Until account deletion | Removed on account deletion |
| MFA secrets (TOTP seed, passkeys, secondary email) | Server-only MFA store | Firestore (GCP) | asia-south1 | Until account deletion | AES-256-GCM encrypted at rest |
| Organization metadata (name, domain, contact) | Organization record (server-managed) | Firestore (GCP) | asia-south1 | Org-controlled (org is controller) | Retained until org deletion |
| Team memberships & permissions | Server-only membership store | Firestore (GCP) | asia-south1 | Until member removal | Removed on leave/erasure |
| Team audit logs | Server-only team audit store | Firestore (GCP) | asia-south1 | 365 days (configurable) | TTL via Firestore field override |
| Support tickets | Support ticket store | Firestore (GCP) | asia-south1 | Anonymized on erasure | PII redacted on account deletion |

## Email Data (Stalwart / AWS SES)

| Category | Collection / Store | Processor | Region | Retention | Notes |
|----------|-------------------|-----------|--------|-----------|-------|
| Mailbox content (messages, attachments) | Stalwart JMAP & Cloudflare R2 | Managed Mail Compute / Cloudflare R2 | ap-south-1 / R2 | Org-controlled (org is controller) | 14-day Spam/Trash auto-purge; 14-day recovery window after account deletion |
| Mailbox metadata (primary email, aliases) | Server-only mailbox directory | Firestore (GCP) | asia-south1 | Org-controlled | Purged on member removal |
| Quarantined messages (DLP/transport) | Server-only quarantine store | Firestore (GCP) | asia-south1 | 90 days (configurable) | Skips expiry while Legal Hold active |
| Outbound email (transactional) | AWS SES | AWS | ap-south-1 | SES sending logs (AWS-controlled) | Welcome, ticket, erasure confirmation |
| DLP rules & transport rules | Server-only mail policy store | Firestore (GCP) | asia-south1 | Org-controlled | Configured by org admins |

## Domain verification and migration

| Category | Collection / Store | Processor | Region | Retention | Notes |
|----------|-------------------|-----------|--------|-----------|-------|
| Verified domains | Firestore | Google Cloud | Mumbai | Organization-controlled | Public DNS remains with the customer’s provider |
| Mail migration archives | Uploads | Firebase Storage | Bucket configuration | Seven-day launch window | Removal initiated on purge or cancellation for claimed uploads |
| Migration connections | Batch credentials | Firestore | Mumbai | Until purge or cancellation initiates removal | Encrypted, readable during transfer |
| Migration jobs | Queue identifiers and fingerprints | Upstash Redis | Deployment dependent | Fingerprints expire after 7 days pending or 90 days confirmed from last update | Job coordination and duplicate prevention |
| Migration history | Mappings, status, checkpoints, errors | Firestore | Mumbai | May remain after credential purge | Admin reporting |

### Connected assistants and MCP

When you authorize a client, it can receive message content, attachment text, addresses, directory entries, shared inbox data and usage information within its permissions. It may also create drafts, move messages or send mail if permitted. The client operator handles returned data under its own terms. Revoking access in RevletMail Settings stops future access but cannot retrieve copies already shared.

Revlet stores mailbox and organization identifiers, credential labels, permission scopes, credential hashes, OAuth client and resource identifiers, and lifecycle timestamps. Revlet does not maintain a separate MCP activity history.

Personal tokens expire after 30, 90 or 365 days or remain valid until revoked if no expiry was chosen. OAuth grants last up to 30 days, with one-hour access tokens. Firestore retains spent refresh digests within the grant for replay detection. Revoked records are scheduled for cleanup after 24 hours. Expired records use asynchronous TTL deletion. Redis retains authorization codes for up to 120 seconds and client registrations for up to 365 days.

## Billing Data (RevenueCat)

| Category | Collection / Store | Processor | Region | Retention | Notes |
|----------|-------------------|-----------|--------|-----------|-------|
| Org entitlements & plan | RevenueCat API | RevenueCat (US) | US-based processor | 180 days (idempotency guard) | Keyed by orgId only; no customer email in code |
| Processed webhook events | Server-only billing event log | Firestore (GCP) | asia-south1 | 180 days (configurable) | Idempotency dedup |

## Security & Compliance Logs

| Category | Collection / Store | Processor | Region | Retention | Notes |
|----------|-------------------|-----------|--------|-----------|-------|
| Mail audit logs | Server-only mail audit log | Firestore (GCP) | asia-south1 | 365 days (configurable) | Immutable append-only |
| Privacy requests (DSAR) | Server-only privacy request store | Firestore (GCP) | asia-south1 | Until resolved + 30 days | `expireAt` set on resolution; hashed email, no raw IP |
| Security incidents | Server-only incident store | Firestore (GCP) | asia-south1 | Until resolved | Super-admin only |
| Erasure logs | Server-only anonymized erasure log | Firestore (GCP) | asia-south1 | Indefinite (anonymized) | UID hash only, no PII |
| Rate limiting state | Server-only rate-limit counters & Upstash Redis | Firestore (GCP) / Upstash Redis | asia-south1 / Upstash | Per-window (TTL) | Hashed keys only |

## Third-Party Processors

| Processor | Data | Region | Mechanism |
|-----------|------|--------|-----------|
| Google Cloud / Firebase | Auth, Firestore, archive storage, diagnostics | Global (US-infrastructure) | No mechanism confirmed |
| AWS (Amplify, SES, SNS, EC2 for Stalwart) | Hosting, email content, mail server | ap-south-1 | No mechanism confirmed |
| Cloudflare (R2, Turnstile) | R2 blobs, IP for bot defence | Global edge | No mechanism confirmed |
| Upstash | Cache, rate limits, migration identifiers and fingerprints | Deployment dependent | No mechanism confirmed |
| RevenueCat | Org ID, entitlements | US-based | No mechanism confirmed |

## Legal Basis Summary

- Account creation: Contract (Terms of Service acceptance recorded at signup)
- Email processing: Contract (org is controller of workspace data)
- Analytics/telemetry: Enabled by default in `app.revlet.me` and `mail.revlet.me` (optional analytics controls in Settings, Admin Center error reporting may continue)
- Security logging: Legitimate interest (fraud prevention, abuse detection)

## Data Subject Rights

- Access/Export: `/app/actions/account-privacy.ts` `exportPersonalAccountData`
- Erasure: Account Privacy settings in Revlet Admin Center
- DSAR intake: `/app/api/privacy/dsar/route.ts` + `/app/actions/privacy-requests.ts`
- Contact: hello@revlet.me (privacy/DSAR/grievance)
