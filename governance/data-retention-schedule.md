# Revlet Platform — Data Retention Schedule

**Effective Date:** December 5, 2026  
**Version:** 2026-12-17  
**Last Updated:** December 17, 2026

---

## 1. Purpose

This Data Retention Schedule defines how long Revlet Platform ("Revlet", "we", "us") retains different categories of personal data, and when and how data is deleted or anonymized. It is designed to comply with the storage limitation principle (GDPR Article 5(1)(e)), the India DPDP Act, 2023, and other applicable data protection laws.

---

## 2. Retention Periods by Data Category

### 2.1 Personal Data (Firebase Auth / Firestore)

| Data Category | Firestore Collection | Retention Period | Disposal Method | Legal Basis for Retention |
|--------------|---------------------|-----------------|-----------------|---------------------------|
| Auth identity (UID, email, phone, photo) | Firebase Auth | Until account deletion | `adminAuth.deleteUser(uid)` | Contract performance |
| User profile (displayName, theme, timezone, locale) | `/users/{uid}` | Until account deletion | Document delete in batch ops | Contract performance |
| MFA secrets (TOTP seed, passkeys, secondary email) | `/users/{uid}/privateMfa` | Until account deletion | Document delete in batch ops | Contract performance |
| MFA challenges | `/users/{uid}/mfaChallenges` | Until consumed or expired | TTL (Firestore override) | Security |
| Organization metadata (name, domain, contact) | `/organizations/{orgId}` | Until org deletion | Org-controlled (controller decision) | Contract performance |
| Team memberships & permissions | `/organizations/{orgId}/members/{uid}` | Until member removal | Document delete on leave/erasure | Contract performance |
| Team audit logs (Paid tier) | `/organizations/{orgId}/teamAuditLogs` | **365 days** | Firestore TTL (`expireAt` field override) | Legitimate interest / security |
| Support tickets | `/supportTickets` | Anonymized on erasure | PII redacted, metadata retained | Contract / legitimate interest |

### 2.2 Email Data (Stalwart / AWS SES / Firestore)

| Data Category | Store | Retention Period | Disposal Method | Legal Basis |
|--------------|-------|-----------------|-----------------|-------------|
| Mailbox content (messages, attachments) | Stalwart JMAP (AWS EC2 Mumbai) | Until org-controlled deletion or mailbox purge | JMAP `Email/set` destroy | Contract (org is controller) |
| Mailbox metadata (primary email, aliases) | `/organizations/{orgId}/mailUsers` | Until member removal or org deletion | `purgeMemberMailbox` action | Contract |
| Deleted mailbox recovery window | Stalwart / Firestore | **14 days** | Auto-purge after 14-day recovery window | Security / data minimization |
| Spam & Trash messages | Stalwart / Cloudflare R2 | **14 days** | Daily JMAP `Email/set` destroy & R2 blob reclamation (`mail-spam-trash-retention.ts`), skipped during active Legal Hold | Security / data minimization |
| Quarantined messages (DLP/transport) | `/organizations/{orgId}/mailQuarantine` | **90 days** | Firestore TTL (`expireAt` field override) | Legitimate interest / security |
| Outbound email (transactional) | AWS SES | AWS-controlled (SES sending logs) | AWS retention | Contract |
| DLP rules & transport rules | `/organizations/{orgId}/mailDlpRules` | Org-controlled | Org admin deletion | Contract |
| Ephemeral 21-day mail | Ephemeral mail orgs | **21 days** | `mail-ephemeral-retention.ts` purge job | User consent (opt-in) |
| Ephemeral purge flag | System config | Disabled by default | Enable via `REVLET_ENABLE_EPHEMERAL_PURGE=true` | Owner decision |

### 2.3 Domain verification and migration

| Data Category | Store | Retention Period | Disposal Method | Legal Basis |
|--------------|-------|-----------------|-----------------|-------------|
| Domain verification | Firestore | Organization-controlled | Remove domain binding | Contract |
| Administrative mail archives | Firebase Storage | Seven-day launch window | Purge or cancellation initiates claimed upload removal. Expiry alone does not establish deletion. | Contract |
| Saved migration credentials | Firestore | Retained across pauses and initial sync | Purge or cancellation initiates removal | Contract |
| Message fingerprints | Upstash Redis | Seven days pending or 90 days confirmed from last update | Redis expiry | Duplicate prevention |
| Migration history | Firestore | No fixed period confirmed | Credential purge can leave mappings, errors and checkpoints | Reporting and troubleshooting |

### 2.4 Billing Data (RevenueCat / Firestore)

| Data Category | Store | Retention Period | Disposal Method | Legal Basis |
|--------------|-------|-----------------|-----------------|-------------|
| Org entitlements & plan | RevenueCat API | RevenueCat-controlled | RevenueCat retention | Contract |
| Processed webhook events | `/organizations/{orgId}/billingProcessedEvents` | **180 days** | Firestore TTL (`expireAt` field override) | Idempotency / legitimate interest |

### 2.5 Security & Compliance Logs

| Data Category | Store | Retention Period | Disposal Method | Legal Basis |
|--------------|-------|-----------------|-----------------|-------------|
| Mail audit logs (Paid tier) | `/organizations/{orgId}/mailAuditLogs` | **365 days** | Firestore TTL (`expireAt` field override) | Legitimate interest / security |
| Privacy requests (DSAR) | `/privacyRequests` | Until resolved + 30 days | Firestore TTL (`expireAt` field override) | Legal obligation |
| Security incidents | `/securityIncidents` | Until resolved | Super-admin deletion | Legitimate interest |
| Erasure logs | `/system/erasureLogs/records` | Indefinite (anonymized) | N/A (no PII stored) | Legal obligation / audit |
| Rate limiting state | `/system/rateLimits/{bucket}` | Per-window (TTL) | Firestore TTL | Security |

---

### MCP credentials and OAuth

Personal tokens expire after 30, 90 or 365 days or remain valid until revoked if no expiry was chosen. OAuth grants last up to 30 days, with one-hour access tokens. Firestore retains spent refresh digests within the grant for replay detection. Revoked records are scheduled for cleanup after 24 hours. Expired records use asynchronous TTL deletion. Redis retains authorization codes for up to 120 seconds and client registrations for up to 365 days.

## 3. Technical Implementation

### 3.1 Firestore TTL Overrides

The following TTL field overrides are configured in `firestore.indexes.json` and must be deployed by the owner:

```json
{
  "collectionGroup": "mailAuditLogs",
  "fieldPath": "expireAt",
  "ttl": true,
  "indexes": []
},
{
  "collectionGroup": "teamAuditLogs",
  "fieldPath": "expireAt",
  "ttl": true,
  "indexes": []
},
{
  "collectionGroup": "billingProcessedEvents",
  "fieldPath": "expireAt",
  "ttl": true,
  "indexes": []
},
{
  "collectionGroup": "mailQuarantine",
  "fieldPath": "expireAt",
  "ttl": true,
  "indexes": []
},
{
  "collectionGroup": "privacyRequests",
  "fieldPath": "expireAt",
  "ttl": true,
  "indexes": []
}
```

### 3.2 Environment Variables for Retention Override

Each retention period can be overridden via environment variable:

| Env Variable | Category | Default (days) |
|--------------|----------|----------------|
| `REVLET_RETENTION_MAIL_AUDIT_LOGS_DAYS` | mailAuditLogs | 365 |
| `REVLET_RETENTION_TEAM_AUDIT_LOGS_DAYS` | teamAuditLogs | 365 |
| `REVLET_RETENTION_BILLING_PROCESSED_EVENTS_DAYS` | billingProcessedEvents | 180 |
| `REVLET_RETENTION_MAIL_QUARANTINE_DAYS` | mailQuarantine | 90 |

To disable retention for a category, set `REVLET_RETENTION_<CATEGORY>=false`.

### 3.3 Legal Hold Exception

If a Legal Hold is active on an organization or mailbox:

- Quarantine messages do **not** receive an `expireAt` timestamp
- Mailbox purge is blocked (`purgeMemberMailbox` returns error)
- Data is retained until the hold is lifted, regardless of retention periods

### 3.4 Backfill Script

A backfill script (`scripts/backfill-retention.mjs`) is available to add `expireAt` to existing documents. It runs in **dry-run mode by default** (logs what it would delete without deleting). Use `--apply` flag to execute deletions.

---

## 4. Legal Hold Procedure

A Legal Hold suspends normal retention and deletion for specified custodians or all mailboxes in an organization.

### 4.1 Creating a Legal Hold

Created by Compliance Admin or Security Admin with step-up MFA. Records:

- Matter name
- Custodian emails (validated against org members)
- Hold all mailboxes (boolean)
- Reason
- Status (active/released)
- Created by, created at

### 4.2 Effects of Legal Hold

| Action | Effect During Active Hold |
|--------|--------------------------|
| Quarantine TTL | No `expireAt` set; message retained indefinitely |
| Mailbox purge | Blocked with error message |
| Account erasure of custodian | Proceeds but org-owned data retained |
| Normal deletion | Suspended for held data |

### 4.3 Releasing a Legal Hold

Released by the same admin role. After release, normal retention schedules resume.

---

## 5. Account Deletion and Erasure

When a user deletes their personal account:

| Data | Action |
|------|--------|
| Firebase Auth identity | Disabled, then deleted |
| User profile (`/users/{uid}`) | Deleted |
| MFA factors | Deleted |
| Org memberships | Removed from all organizations |
| Team member docs | Deleted |
| Support ticket PII | Anonymized (`ownerId: 'erased'`, PII fields redacted) |
| Org-owned data (mailboxes, migration records) | Retained under org retention policy |
| Erasure receipt | Written to `/system/erasureLogs/records` (UID hash only, no PII) |
| Confirmation email | Sent to captured email address (non-sensitive) |
| Deleted email account recovery window | **14 days** — soft-deleted mailboxes are retained for 14 days before permanent purge |

---

## 6. Data Minimization Principles

We apply the following data minimization controls:

- **Collection:** Only collect data necessary for the Service (address and phone number are optional at signup)
- **Storage:** TTL-based automatic deletion for logs and quarantine
- **Access:** Role-based access control; users can only access their own org's data
- **Analytics:** Telemetry enabled by default in `app.revlet.me` and `mail.revlet.me` with optional analytics controls in Settings. Admin Center crash reporting may continue.
- **Email headers:** Stripped of injection attempts; no reserved headers allowed

---

## 7. Owner Review Checklist

Before publication, the owner must:

- [ ] Confirm retention periods for each data category
- [ ] Deploy `firestore.indexes.json` TTL overrides
- [ ] Review dry-run output of backfill script before enabling purge
- [ ] Enable `REVLET_ENABLE_EPHEMERAL_PURGE=true` if ephemeral mail purge is desired
- [ ] Set `REVLET_AWS_REGION` in Amplify environment (already `ap-south-1`)

---

## 8. Contact

**Shivam Yadav** (data controller)  
**Email:** hello@revlet.me  
---

*End of Data Retention Schedule*
