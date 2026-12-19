# Revlet Platform — Security Whitepaper

**Version:** 2026-12-17  
**Last Updated:** December 17, 2026  
**Scope:** Revlet Admin Center, RevletMail, Revlet Migrator and revlet.me

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Architecture Overview](#2-architecture-overview)
3. [Identity and Authentication](#3-identity-and-authentication)
4. [Authorization and Multi-Tenant Isolation](#4-authorization-and-multi-tenant-isolation)
5. [Data Protection and Encryption](#5-data-protection-and-encryption)
6. [API and Endpoint Security](#6-api-and-endpoint-security)
7. [Input Validation and Sanitization](#7-input-validation-and-sanitization)
8. [Rate Limiting and Abuse Prevention](#8-rate-limiting-and-abuse-prevention)
9. [Audit Logging and Observability](#9-audit-logging-and-observability)
10. [Content Security Policy and Frontend Protections](#10-content-security-policy-and-frontend-protections)
11. [Domain verification and migration](#11-domain-verification-and-migration)
12. [Email Security](#12-email-security)
13. [Billing Security](#13-billing-security)
14. [Data Lifecycle and Retention](#14-data-lifecycle-and-retention)
15. [Incident Response and Breach Management](#15-incident-response-and-breach-management)
16. [Third-Party Processors](#16-third-party-processors)
17. [Security Limitations and Residual Risks](#17-security-limitations-and-residual-risks)
18. [Security Contact](#18-security-contact)

---

## 1. Executive Summary

Revlet uses Firebase Authentication and Firestore for the Admin Center. RevletMail connects signed-in users to Stalwart through server routes. Revlet Migrator runs background transfer jobs. Amazon Web Services supports hosting and mail delivery. Cloudflare provides network services, bot checks and object storage.

The security model is built on the following principles:

- **Default deny:** Firestore and Storage rules deny all access by default; explicit rules grant least-privilege access.
- **Multi-tenant isolation:** Protected workspace operations check membership, role and resource ownership.
- **Defense in depth:** Authentication, authorization, rate limiting, input validation, encryption, and audit logging operate at multiple layers.
- **Fail-closed:** Missing or invalid configuration (encryption keys, signing secrets) causes the application to reject operations rather than degrade silently.

---

## 2. Architecture Overview

| Component | Technology | Role |
|-----------|-----------|------|
| Application hosting | AWS Amplify | Next.js app serving app.revlet.me |
| Marketing site | Cloudflare Workers Static Assets | revlet.me |
| Authentication | Firebase Auth | User identity, email/password, session management |
| Database | Firestore (Native, asia-south1) | Organizations, users, teams, audit logs, mail metadata |
| Mail server | Stalwart (self-hosted, AWS EC2 Mumbai) | SMTP/IMAP mailbox storage and delivery |
| Email sending | AWS SES (ap-south-1) | Transactional email delivery |
| Revlet Migrator | Background workers, Upstash Redis and Firebase Storage | Job coordination, archive staging and JMAP import |
| Object storage | Cloudflare R2 | Email attachments, backups |
| Bot protection | Cloudflare Turnstile | Signup and form verification |
| Billing | RevenueCat | Subscription entitlements |

---

## 3. Identity and Authentication

### 3.1 User Authentication

Authentication is handled by Firebase Authentication:
- Email/password authentication with Firebase's built-in password hashing (scrypt)
- Multi-factor authentication (MFA) support including TOTP (time-based one-time passwords) and passkeys (WebAuthn)
- Session management via Firebase ID tokens and refresh tokens
- The shared organization helper uses `verifyIdToken(idToken, true)` for administrator actions.

### 3.2 MFA Architecture

The platform implements three MFA-related token types, each with a dedicated cryptographic purpose:

| Token Type | Purpose | TTL | Signing |
|------------|---------|-----|---------|
| Step-Up MFA | Authorize privileged actions (invite acceptance, migration launch, MFA enforcement) | 5 minutes | HMAC-SHA256 with dedicated key |
| MFA Session | Persist MFA-verified session | 14 days | HMAC-SHA256 with dedicated key |
| OTP Verification | Verify TOTP enrollment | Session-bound | HMAC-SHA256 with dedicated key |

Each token type uses a unique HKDF-derived signing key with a purpose-specific salt (`revlet-mfa-salt:${purpose}`). Legacy tokens signed with the previous static salt (`revlet-stepup-salt`) are accepted during a dual-verify migration window.

### 3.3 Session security

The Admin Center supports passkeys and authenticator codes. Its MFA cookie lasts up to 14 days. Selected operations, including migration launch and credential purge, require a separate five-minute step-up token.

RevletMail uses AES-256-GCM for its session cookie. A normal session lasts 24 hours per issue. Pending MFA and sensitive-action checks use ten-minute windows. A trusted browser cookie can last seven days. In production, HttpOnly cookies restrict access by page scripts. The browser may still hold cached mail, so sign out and clear site data on shared devices.

---

## 4. Authorization and Multi-Tenant Isolation

### 4.1 Centralized Access Control

The Admin Center checks Firebase identity and organization ownership or active membership for protected actions. Shared access uses verified email and a membership record keyed by user ID. Permissions distinguish mailbox administration, security, compliance and migration. A configured domain restriction limits which targets a migration administrator can select. The shared authorization helper checks token revocation. Webmail and internal service calls use separate credentials.

### 4.2 Role-Based Access Control (RBAC)

| Role | Permissions | Typical Use |
|------|-------------|-------------|
| Organization Super Admin | All permissions | Organization owner, full control |
| Security Admin | Security: Admin, Email: Read | Quarantine, DLP, MFA policies, audit exports |
| Compliance Admin | Compliance: Admin, Email: Read | Legal holds, eDiscovery, audit logs |
| Migration permissions | Migration: Read or Migration: Manage | Batch visibility or management |
| Help Desk Admin | HelpDesk: Admin, Email: Read | Password resets, account unsuspend, diagnostics |
| Custom | User-selected subset | Granular permission assignment |

### 4.3 Multi-Tenant Isolation

- Firestore rules use a default-deny catch-all (`allow read, write: if false`)
- Organization-scoped collections (`/organizations/{orgId}/...`) are only readable/writable by verified members
- `memberPermissions` map keys are derived from escaped email addresses, preventing injection via malformed keys
- Server-managed domain bindings associate active mail domains with organizations.

---

## 5. Data Protection and Encryption

### 5.1 Encryption at Rest

- **Firestore:** Google Cloud Firestore encrypts all data at rest by default (Google-managed keys)
- **AWS SES/SNS:** AWS-managed encryption at rest
- **Cloudflare R2:** Cloudflare-managed encryption at rest
- **Application-level:** Saved migration credentials use versioned AES-256-GCM envelopes.

### 5.2 Encryption Key Management

| Key | Purpose | Requirement |
|-----|---------|-------------|
| `TOKEN_ENCRYPTION_SECRET` | Encrypt migration credentials | Mandatory in production; 32+ bytes; key versioning supported |
| `MFA_SIGNING_SECRET` | Sign MFA step-up/session/OTP tokens | Mandatory in production; 32+ bytes |
| `CRON_SECRET` | Authenticate internal cron jobs | Mandatory; separate from other secrets |
| `FIREBASE_SERVICE_ACCOUNT_KEY` | Firebase Admin SDK | Server-side only |

Key rotation is supported via `TOKEN_ENCRYPTION_SECRET_PREVIOUS` for legacy ciphertext decryption. Each encrypted payload includes a `keyVersion` field to enable rotation without data loss.

### 5.3 Encryption in Transit

Web access uses HTTPS. Server-to-server mail delivery depends on the receiving system and its TLS configuration. RevletMail is not an end-to-end encrypted mailbox. Revlet does not use message content for advertising or AI training.

### 5.4 Secrets Handling

Production operators should separate secrets for migration callbacks, credential encryption and certificate signing. Validate provider permissions, restore procedures, queue recovery and archive cleanup in the deployed environment. A source review alone cannot confirm those settings.

## 6. API and Endpoint Security

### 6.1 Server Actions

Sensitive actions use server-side authorization, input validation, rate limits and, for selected changes, fresh MFA. Enforcement varies by endpoint. Clients cannot grant themselves a role by changing the interface.

### 6.2 API Route Protection

| Endpoint | Protection |
|----------|------------|
| `/api/auth/mfa` | Bearer token + rate limit (10 req/min/UID) |
| `/api/billing/revenuecat/webhook` | Bearer token auth + content-type validation + timestamp validation |
| `/api/cron/schedule-run` | `CRON_SECRET` only (other secrets removed) |
| `/api/mail/v1/mta-hook` | `STALWART_MTA_HOOK_SECRET` bearer auth |
| `/api/mail/v1/sns-bounce` | SNS signature verification + URL allowlisting |
| `/api/mail/v1/governance` | `REVLET_MAIL_INTERNAL_SECRET` bearer auth |
| `/api/privacy/dsar` | Public JSON endpoint + Turnstile + rate limit (5/hr/IP) |

### 6.3 Webhook Security

- RevenueCat webhook: Bearer token auth, `application/json` content-type required, event timestamp validated (no future timestamps >5 minutes), idempotency via event ID deduplication
- AWS SNS bounce: Signature verification, URL allowlisting (only official SNS regional hosts), action/topic/token validation

---

## 7. Input Validation and Sanitization

### 7.1 Email Header Injection Prevention

- Header values are stripped of `\r`, `\n`, and null characters
- Additional control characters and Unicode line separators are rejected
- Strict allowlist validation for email addresses

### 7.2 Domain checks

Firestore rules restrict direct client access to secrets, migration tasks and archive records. Server-side checks remain essential because privileged service clients can access these records. Revlet checks public mail records and the domain binding. Customers publish MX, SPF, DKIM and DMARC records through their own DNS provider.

### 7.3 Invitation Token Security

- Invitation tokens are 24-byte base64url values (144 bits of entropy)
- Tokens are hashed (SHA-256) before storage
- Tokens have embedded expiry timestamps in addition to Firestore `expiresAt`
- Step-up MFA is required to accept invitations
- Rate limiting applies to invitation acceptance attempts

### 7.4 ReDoS Prevention

- Test validation patterns against large and malformed inputs.
- Domain validation uses bounded character classes

---

## 8. Rate Limiting and Abuse Prevention

### 8.1 Implementation

Rate limiting is implemented via `enforceRateLimit()` using Firestore transactions:
- Keys are SHA-256 hashed before storage (raw IPs/emails are never persisted)
- Fixed-window counters in the shared Firestore limiter. Some services also use Redis.
- Per-bucket isolation (invite, migration, governance, MFA, etc.)

### 8.2 Rate Limits by Endpoint

| Endpoint/Action | Limit | Window | Key |
|-----------------|-------|--------|-----|
| MFA requests | 10 | 60 seconds | UID |
| Team invitations | 5 | 60 seconds | UID |
| Invitation acceptance | 10 | 60 seconds | UID |
| Invite resends | 5 | 60 seconds | UID |
| Migration launch | 5 | 60 seconds | UID |
| Zone operations | 5 | 60 seconds | UID |
| IMAP connection test | 10 | 60 seconds | UID |
| Migration error export | 5 | 60 seconds | UID |
| Governance reads | 10 | 60 seconds | UID |
| Legal hold writes | 5 | 60 seconds | UID |
| Member mailbox purge | 5 | 60 seconds | Admin UID |
| Public DSAR requests | 5 | 1 hour | IP hash |

---

## 9. Audit Logging and Observability

### 9.1 Mail Audit Logs

Selected mail operations use `logMailAuditEvent()`:
- Actor UID and email
- Action type (e.g., `MESSAGE_QUARANTINED`, `LEGAL_HOLD_CREATED`, `MEMBER_MAILBOX_PURGED`)
- Target resource
- Metadata (reason, matched rule, subject)
- Timestamp and `expireAt` for TTL-based retention (365 days default)

### 9.2 Team Audit Logs

Selected team and organization actions record:
- Actor, action, target organization
- Timestamp with TTL (365 days default)

### 9.3 Erasure Logs

Account deletions are recorded with:
- Hashed UID (SHA-256, first 24 hex chars)
- Counts of removed memberships, team docs, and anonymized tickets
- Timestamp. A hashed UID may still be linkable to an individual.

### 9.4 Security Incidents

A `securityIncidents` collection records:
- Category (MFA lockout spike, rate limit abuse, bulk export, etc.)
- Data types affected
- Affected count
- Status (draft, investigating, confirmed, resolved, false positive)
- Detection and notification timestamps

---

## 10. Content Security Policy and Frontend Protections

### 10.1 Nonce-Based CSP

- Per-request CSP nonce generated via `crypto.randomUUID()`
- The Admin Center uses a nonce-based script policy. Check effective headers for each deployment.
- Inline scripts (JSON-LD) receive the nonce attribute
- Style-src allows `'unsafe-inline'` for CSS-in-JS (required by component library)
- `frame-ancestors: 'self'` prevents clickjacking
- `base-uri: 'self'` and `form-action: 'self'` prevent base injection and form hijacking

### 10.2 Diagnostics and user choices

The website diagnostic preference is off by default on revlet.me. Firebase Analytics, Performance Monitoring and Crashlytics are enabled by default in the Admin Center and RevletMail. Each site stores a separate choice in this browser. Change the website preference on revlet.me, the Admin Center preference in Account Settings and the webmail preference in Mail Settings.

Diagnostics can include page and feature events, browser and device information, timing, error details and identifiers. The Admin Center can associate events with your Firebase user ID. The Admin Center setting controls Analytics and Performance Monitoring. Crashlytics can still record errors after you opt out. Changing a preference does not erase earlier reports or disable security logs.

### 10.3 Other Headers

- `X-Content-Type-Options: nosniff`
- `X-Frame-Options: SAMEORIGIN`
- `Referrer-Policy: strict-origin-when-cross-origin`
- `Permissions-Policy: camera=(), microphone=(), geolocation=()`
- `Strict-Transport-Security` (production only)

### 10.4 Path Traversal Protection

- Middleware rejects paths containing `..`, `%2e%2e`, `%2e.`, or `.%2e`
- Sensitive file patterns (`.env`, `.git`, `.ssh`, `.aws`, `.pem`, `.key`, etc.) are blocked with 403

---

## 11. Domain verification and migration

Firestore rules restrict direct client access to secrets, migration tasks and archive records. Server-side checks remain essential because privileged service clients can access these records. Revlet checks public mail records and the domain binding. Customers publish MX, SPF, DKIM and DMARC records through their own DNS provider.

### 11.1 Revlet Migrator and imports

Queue entries in Upstash Redis identify the organization, batch and task. Revlet stores saved source credentials separately using AES-256-GCM. A worker requests a lease through an HTTPS callback signed with HMAC-SHA256. The control plane checks the timestamp, single-use nonce, batch state, destination account and domain binding before returning the task. A shared service credential may authorize more than one source mailbox. Limit grants at the source.

IMAP connections use validated public addresses and certificate checks with TLS on port 993 or STARTTLS on port 143. Google Workspace and Microsoft 365 transfers use provider APIs. Administrative EML and MBOX files use Firebase Storage and time-limited signed download links. With self-service enabled, RevletMail separately checks the active mailbox and organization policy before importing into the signed-in inbox.

Workers renew leases and record checkpoints and fingerprints to reduce duplicate imports. A retry or provider interruption can still produce gaps or duplicates. Review errors and compare source and destination mail before changing MX records.

### 11.2 Credentials and cleanup

Admin archive uploads have a seven-day window for starting a migration. Completion with credential purge or cancellation initiates removal of the saved batch credentials and claimed uploads. Pausing or finishing the initial copy keeps credentials available for a later sync. Upload expiry alone does not confirm physical deletion.

Upstash Redis stores queue identifiers and message fingerprints. Pending fingerprint sets expire seven days after their last update and confirmed sets after 90 days. Batch summaries, mappings, checkpoints and errors can remain in the workspace after credentials are removed. Imported mail follows the destination mailbox rules. Source copies and provider permissions remain under your control.

After verification, use Complete and Purge in the Admin Center and revoke temporary grants at the source. A completion certificate summarizes recorded counts and purge status. It cannot prove that every message is identical or that a provider has revoked a grant.

---

## 12. Email Security

### 12.1 Mail Flow

- Inbound email processed by Stalwart mail server (self-hosted, AWS Mumbai)
- Outbound email sent via AWS SES
- Mail domains bound to organizations via `mailDomainBindings` collection
- Sender authorization verified against mailbox ownership or shared mailbox delegation

### 12.2 Data Loss Prevention (DLP)

- Outbound messages are evaluated against DLP rules
- Matching messages are quarantined (up to 250K characters of body text/HTML stored)
- Quarantine entries have TTL (90 days default) unless under Legal Hold
- DLP audit events are logged

### 12.3 Legal Holds

- Compliance Admins can place Legal Holds on specific custodians or all mailboxes
- Held messages are exempt from quarantine TTL and mailbox purge
- Test hold scope before destructive changes, including bulk deletion.

### 12.4 Mailbox Purge

- Organization admins can purge a member's mailbox (Stalwart messages + quarantine entries + aliases)
- Requires step-up MFA + Compliance/Security Admin permission
- Blocked if Legal Hold applies to the target user or organization-wide
- Rate limited (5 purges/minute per admin)

### 12.5 Ephemeral Mail

- Optional 21-day auto-delete mailboxes
- Purge disabled by default (dry-run mode); enable via `REVLET_ENABLE_EPHEMERAL_PURGE=true`
- Dry-run reports what would be deleted without deleting

---

## 13. Billing Security

### 13.1 RevenueCat Integration

- Organizations keyed by `orgId` (no customer email stored in RevenueCat)
- Webhook authenticity verified via Bearer token
- Event timestamps validated (no future timestamps)
- Idempotency via event ID deduplication
- Out-of-order event rejection (stale events ignored)
- Authoritative entitlement fetch from RevenueCat API on sync

### 13.2 Billing Event Storage

- Processed events stored with `expireAt` TTL (180 days default)
- Stale-event guard prevents processing events older than the last known event

---

## 14. Data Lifecycle and Retention

### 14.1 Retention Schedule

| Data Category | Retention | Disposal |
|--------------|-----------|----------|
| Mail audit logs | 365 days | Firestore TTL |
| Team audit logs | 365 days | Firestore TTL |
| Billing processed events | 180 days | Firestore TTL |
| Quarantined messages | 90 days | Firestore TTL (skip if Legal Hold) |
| Privacy requests (DSAR) | Resolved + 30 days | Firestore TTL |
| Support tickets | Anonymized on erasure | PII redacted, metadata retained |
| Standard mailboxes | Unlimited | Organization-controlled |
| Spam & Trash messages | 14 days | Daily JMAP/R2 purge job (skip if Legal Hold) |
| Ephemeral mail | 21 days | Optional purge job |
| Invoices/billing records | Owner-controlled | Owner decision |
| Erasure logs | Indefinite | Pseudonymous UID hash and counts |

### 14.2 Account Deletion

When a user deletes their account:
1. Firebase Auth user is disabled (fail-closed if mid-erasure failure)
2. Refresh tokens revoked
3. Organization memberships removed
4. Team member docs deleted
5. MFA factors and challenges deleted
6. Support ticket fields redacted (ownerId set to 'erased', PII fields redacted)
7. User doc deleted
8. Firebase Auth user permanently deleted
9. Erasure receipt recorded (hashed UID, counts only)
10. Confirmation email sent (non-fatal)

### 14.3 Data Subject Rights

- Access: Personal data export via `exportPersonalAccountData()`
- Erasure: Account deletion flow
- Portability: JSON export of profile, MFA metadata, workspaces, memberships, support tickets
- Rectification: Account settings updates
- Objection: Telemetry consent withdrawal
- DSAR intake: Email-based (`hello@revlet.me`) with identity verification

---

## 15. Incident Response and Breach Management

### 15.1 Detection

Incident categories include:
- MFA lockout spikes
- Rate-limit denial spikes
- Bulk export events

### 15.2 Notification Clocks

| Notice | Deadline | Trigger |
|--------|----------|---------|
| CERT-In (India) | 6 hours | Listed cyber incident |
| Supervisory authority (GDPR/UK GDPR) | 72 hours | Risk to rights and freedoms |
| Affected data subjects | Without undue delay | High risk |
| Affected customer (processor) | Without undue delay | Customer data affected |

### 15.3 Process

1. Detect → incident draft created
2. Assess (within 4 hours) → determine scope and triggers
3. Decide → independent decision per notice type
4. Notify → approved template, owner approval
5. Remediate → contain, eradicate, recover
6. Document → all actions recorded in incident doc

---

## 16. Third-Party Processors

| Processor | Purpose | Data | Location | Mechanism Status |
|-----------|---------|------|----------|------------------|
| Google Cloud / Firebase | Auth, Firestore, Analytics | Email, UID, phone, MFA data | Global infrastructure | No mechanism confirmed |
| AWS (Amplify, SES, SNS, EC2) | Hosting, email, notifications, mail compute | Email content, metadata, logs | ap-south-1 (Mumbai) | No mechanism confirmed |
| Cloudflare | Edge, R2 storage and Turnstile | Mail objects, network information | Global / APAC | No mechanism confirmed |
| Upstash | Caching, rate limits and migration jobs | Identifiers, fingerprints and cached data | Deployment dependent | No mechanism confirmed |
| RevenueCat | Subscription management | Org ID, entitlements | United States | No mechanism confirmed |

No mechanism confirmed. We have not verified a specific cross-border transfer mechanism for each provider. Processing may take place in countries with different privacy protections.

---

## 17. Security Limitations and Residual Risks

The following limitations are acknowledged:

1. **Single owner:** Breach response and security incident handling currently rely on a single named owner. There is no designated backup owner.

2. **Third-party dependencies:** Security of Firebase, AWS, Cloudflare, Upstash, source providers and RevenueCat services depends on their respective security postures. Transfer mechanisms are unverified.

3. **Client-side trust:** Client-side input validation (password length, etc.) is supplemented by server-side validation, but client-side controls can be bypassed.

4. **Independent audit status:** This whitepaper is based on internal engineering review. No independent penetration test or third-party certification audit has been completed yet.

5. **Telemetry identifier:** Firebase Analytics receives the Firebase UID, which is pseudonymous but linkable to the user's account by Revlet and potentially by Google with appropriate access.

6. **Legal hold bypass risk:** If Legal Hold logic is bypassed or misconfigured, retained data may not be purged as expected.

---

## 18. Security Contact

**Shivam Yadav** (sole proprietor operating Revlet Platform)  
**Email:** hello@revlet.me (security, privacy, DSAR, grievance)  
---

## Appendix A: Summary of Security Controls

| Control | Implementation |
|---------|---------------|
| Default-deny database rules | Catch-all deny policy with explicit, minimal allow rules |
| Organization-scoped data access | Server-side tenant membership and permission checks on protected actions |
| MFA with TOTP + Passkeys | TOTP verification, hardware passkey enrollment, and step-up verification |
| AES-256-GCM token encryption | Dedicated encryption key, HKDF derivation, and key versioning |
| Rate limiting | Fixed-window rate limiting with hashed client identifiers |
| Nonce-based CSP | Per-request script nonce without unsafe inline script execution |
| Path traversal blocking | Request middleware rejects directory traversal and encoded variants |
| Sensitive file blocking | Direct access to configuration and private key patterns blocked with 403 |
| Webhook timestamp validation | Billing webhooks validated for cryptographic signature and timestamp freshness |
| Scheduled job isolation | Dedicated secret authentication for automated maintenance tasks |
| Legal hold enforcement | Automated and manual mailbox purge blocked while a Legal Hold is active |
| Account erasure | Authenticated account deletion with data anonymization and erasure receipt |
| DSAR intake | Verified privacy request workflow via hello@revlet.me |
| Breach incident tracking | Dedicated security incident log and owner escalation workflow |

---

*End of Security Whitepaper*
