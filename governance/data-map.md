# Revlet — Data Map

Data categories → Firestore collection / external processor → region → retention.

## Personal Data (Firebase Auth / Firestore)

| Category | Collection / Store | Processor | Region | Retention | Notes |
|----------|-------------------|-----------|--------|-----------|-------|
| Auth identity (UID, email, phone, photo) | Firebase Auth | Google Cloud / Firebase | Google global infrastructure (not region-selectable) | Until account deletion | Deleted via `deletePersonalAccount` |
| User profile (displayName, theme, timezone, locale) | `/users/{uid}` | Firestore (GCP) | asia-south1 (Mumbai) | Until account deletion | Deleted via `deletePersonalAccount` |
| MFA secrets (TOTP seed, passkeys, secondary email) | `/users/{uid}/privateMfa` | Firestore (GCP) | asia-south1 (Mumbai) | Until account deletion | AES-256-GCM encrypted at rest |
| Organization metadata (name, domain, contact) | `/organizations/{orgId}` | Firestore (GCP) | asia-south1 (Mumbai) | Org-controlled (org is controller) | Retained until org deletion |
| Team memberships & permissions | `/organizations/{orgId}/members/{uid}` | Firestore (GCP) | asia-south1 (Mumbai) | Until member removal | Removed on leave/erasure |
| Team audit logs | `/organizations/{orgId}/teamAuditLogs` | Firestore (GCP) | asia-south1 (Mumbai) | 365 days (configurable) | TTL via Firestore field override |
| Support tickets | `/supportTickets` | Firestore (GCP) | asia-south1 (Mumbai) | Anonymized on erasure | PII redacted on account deletion |

## Email Data (Stalwart / AWS SES)

| Category | Collection / Store | Processor | Region | Retention | Notes |
|----------|-------------------|-----------|--------|-----------|-------|
| Mailbox content (messages, attachments) | Stalwart JMAP & Cloudflare R2 | Self-hosted (AWS EC2) / Cloudflare R2 | ap-south-1 (Mumbai) / R2 | Org-controlled (org is controller) | 14-day Spam/Trash auto-purge; 14-day recovery window after account deletion |
| Mailbox metadata (primary email, aliases) | `/organizations/{orgId}/mailUsers` | Firestore (GCP) | asia-south1 (Mumbai) | Org-controlled | Purged on member removal |
| Quarantined messages (DLP/transport) | `/organizations/{orgId}/mailQuarantine` | Firestore (GCP) | asia-south1 (Mumbai) | 90 days (configurable) | Skips expiry while Legal Hold active |
| Outbound email (transactional) | AWS SES | AWS | ap-south-1 (Mumbai) | SES sending logs (AWS-controlled) | Welcome, ticket, erasure confirmation |
| DLP rules & transport rules | `/organizations/{orgId}/mailDlpRules`, `mailTransportRules` | Firestore (GCP) | asia-south1 (Mumbai) | Org-controlled | Configured by org admins |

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
| Processed webhook events | `/organizations/{orgId}/billingProcessedEvents` | Firestore (GCP) | asia-south1 (Mumbai) | 180 days (configurable) | Idempotency dedup |

## Security & Compliance Logs

| Category | Collection / Store | Processor | Region | Retention | Notes |
|----------|-------------------|-----------|--------|-----------|-------|
| Mail audit logs | `/organizations/{orgId}/mailAuditLogs` | Firestore (GCP) | asia-south1 (Mumbai) | 365 days (configurable) | Immutable append-only |
| Privacy requests (DSAR) | `/privacyRequests` | Firestore (GCP) | asia-south1 (Mumbai) | Until resolved + 30 days | `expireAt` set on resolution; hashed email, no raw IP |
| Security incidents | `/securityIncidents` | Firestore (GCP) | asia-south1 (Mumbai) | Until resolved | Super-admin only |
| Erasure logs | `/system/erasureLogs/records` | Firestore (GCP) | asia-south1 (Mumbai) | Indefinite (anonymized) | UID hash only, no PII |
| Rate limiting state | `/system/rateLimits/{bucket}` & Upstash Redis | Firestore (GCP) / Upstash Redis | asia-south1 (Mumbai) / Upstash | Per-window (TTL) | Hashed keys only |

## Third-Party Processors

| Processor | Data | Region | Mechanism |
|-----------|------|--------|-----------|
| Google Cloud / Firebase | Auth, Firestore, archive storage, diagnostics | Global (US-infrastructure) | No mechanism confirmed |
| AWS (Amplify, SES, SNS, EC2 for Stalwart) | Hosting, email content, mail server | ap-south-1 (Mumbai) | No mechanism confirmed |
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
- Erasure: `/app/actions/account-privacy.ts` `deletePersonalAccount`
- DSAR intake: `/app/api/privacy/dsar/route.ts` + `/app/actions/privacy-requests.ts`
- Contact: hello@revlet.me (privacy/DSAR/grievance)
