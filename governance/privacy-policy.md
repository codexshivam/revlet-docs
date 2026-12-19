# Revlet Platform — Privacy Policy

**Effective Date:** December 5, 2026  
**Version:** 2026-12-17  
**Last Updated:** December 17, 2026

---

## 1. Introduction

Revlet operates the website (revlet.me), the Admin Center (app.revlet.me), RevletMail (mail.revlet.me) and Revlet Migrator, the background service for organization mail transfers. We control account administration, billing, security and support data for our own purposes. For workspace content, including imported messages, we process data on the instructions of the customer organization. Contact the organization about its use of your mail.

This Privacy Policy explains:
- What personal data we collect and why
- How we use, store, and share your data
- Where your data is stored and transferred
- Your rights under data protection laws
- How to contact us

This policy applies to all users of the Revlet Platform, worldwide.

---

## 2. Identity of the Data Controller

The data controller responsible for your personal data under this Privacy Policy is:

**Shivam Yadav** (individual / sole proprietor operating Revlet Platform)  
**Email (Privacy / DSAR / Grievance):** hello@revlet.me  
**Also available at:** hello@revlet.me  
---

## 3. Personal Data We Collect

### 3.1 Data You Provide Directly

When you create an account or set up an organization, we collect:

| Data Category | Examples | Purpose | Legal Basis |
|--------------|----------|---------|-------------|
| Identity data | Full name, email address | Account creation, authentication, communication | Contract (Terms of Service) |
| Credentials | Password (hashed, not stored in plaintext) | Secure authentication | Contract |
| Contact data | Physical address, phone number (optional) | Account recovery, billing, support | Contract (optional field) |
| Organization data | Organization name, domain, contact details | Workspace provisioning and domain verification | Contract |
| Legal acceptance | Terms version, privacy version, acceptance timestamp, age confirmation | Proof of contractual acceptance | Legal obligation / Contract |

### 3.2 Data Collected Automatically

When you use the Service, we automatically collect:

| Data Category | Examples | Purpose | Legal Basis |
|--------------|----------|---------|-------------|
| Technical data | IP address, browser type, device information, operating system | Security, fraud prevention, bot detection (Cloudflare Turnstile), diagnostics | Legitimate interest |
| Usage data | Page events, features, timestamps and identifiers | Diagnostics and performance monitoring | Consent where required, otherwise applicable legitimate interests |
| Authentication tokens | Firebase ID tokens, session tokens, refresh tokens | Maintaining your logged-in session | Contract |
| MFA data | TOTP verification events, passkey registration, step-up tokens | Account security, step-up authentication | Contract |

### 3.3 Email Data (RevletMail)

If you use RevletMail, we process email-related data:

| Data Category | Examples | Purpose | Legal Basis |
|--------------|----------|---------|-------------|
| Email content | Message bodies, attachments, headers | Message delivery, storage, DLP scanning, quarantine | Contract (org is controller of workspace data) |
| Email metadata | Sender, recipients, subject, timestamps, message IDs | Routing, delivery tracking, audit logging | Contract |
| Mailbox configuration | Primary email, aliases, groups, shared mailboxes | Mailbox provisioning, access control | Contract |
| Audit logs | Login events, message actions, admin actions | Security, compliance, incident investigation | Legitimate interest |

### 3.4 Revlet Migrator and personal imports

An authorized administrator can ask Revlet Migrator to copy mail from Google Workspace, Microsoft 365, an IMAP server or an uploaded EML or MBOX archive. Where the organization enables personal imports, a user can upload an archive directly to their own RevletMail inbox.

To connect and copy mail, we process source and destination addresses, mailbox mappings, provider settings, folders, flags, timestamps, message bodies, headers and attachments. Messages may contain information about correspondents who do not use Revlet. Depending on the connection, we also process passwords, app passwords, service account keys, OAuth tokens or application secrets.

Revlet encrypts saved source credentials for the batch. The worker needs readable credentials and message content during transfer. We use task identifiers, progress, sync checkpoints, message fingerprints and error details to resume work, diagnose failures and reduce duplicates. Authorized administrators can see migration status and export error reports.

### 3.5 Sensitive information and limits on use

- Messages, attachments, imported archives and support requests may contain sensitive information about users and other people.
- We do **not** knowingly collect personal data from children under 18. See Section 11.
- We do **not** sell or share your personal information with third parties for marketing purposes.

---

### Connected assistants and MCP

When you authorize a client, it can receive message content, attachment text, addresses, directory entries, shared inbox data and usage information within its permissions. It may also create drafts, move messages or send mail if permitted. The client operator handles returned data under its own terms. Revoking access in RevletMail Settings stops future access but cannot retrieve copies already shared.

Revlet stores mailbox and organization identifiers, credential labels, permission scopes, credential hashes, OAuth client and resource identifiers, and lifecycle timestamps. Revlet does not maintain a separate MCP activity history.

## 4. How We Use Your Personal Data

We use your personal data for the following purposes:

1. **Account and organization management** — Creating and maintaining your account, provisioning your organization workspace, managing team memberships and permissions.
2. **Authentication and security** — Verifying your identity, enforcing multi-factor authentication (MFA), detecting and preventing fraud and unauthorized access.
3. **Email service delivery** — Sending, receiving, storing, and searching email messages; running data loss prevention (DLP) scans; managing quarantine.
4. Check public domain records for verification and mail routing, and transfer mail at your direction.
5. **Billing and entitlements** — Processing subscription status via RevenueCat, managing plan limits and quotas.
6. **Customer support** — Responding to support tickets, troubleshooting issues, sending transactional emails (welcome messages, ticket confirmations, erasure confirmations).
7. **Legal compliance** — Fulfilling data subject rights requests, responding to lawful authority requests, maintaining audit logs.
8. **Service improvement** — Diagnostics, error reporting (Crashlytics), and performance monitoring (enabled by default in `app.revlet.me` and `mail.revlet.me`; users can opt out anytime in Settings).

---

## 5. Legal Basis for Processing (GDPR / UK GDPR)

| Processing Activity | Legal Basis |
|--------------------|-------------|
| Account creation and authentication | **Contract** — necessary to perform our Terms of Service |
| Email delivery and mailbox management | **Contract** — necessary to provide the email service |
| Domain verification and migration | Contract for service delivery and customer instructions for workspace content |
| Billing and entitlements | **Contract** — necessary to process subscriptions |
| Security logging and fraud prevention | **Legitimate interest** — protecting our systems and users |
| Audit logging | **Legitimate interest** and **legal obligation** — security and compliance |
| Optional diagnostics | Consent where required by applicable law. Otherwise we rely on legitimate interests in reliability and performance where permitted. |

The website diagnostic preference is off by default on revlet.me. Firebase Analytics, Performance Monitoring and Crashlytics are enabled by default in the Admin Center and RevletMail. Each site stores a separate choice in this browser. Change the website preference on revlet.me, the Admin Center preference in Account Settings and the webmail preference in Mail Settings.

Diagnostics can include page and feature events, browser and device information, timing, error details and identifiers. The Admin Center can associate events with your Firebase user ID. The Admin Center setting controls Analytics and Performance Monitoring. Crashlytics can still record errors after you opt out. Changing a preference does not erase earlier reports or disable security logs. See the [Cookie Policy](cookie-policy.md) for device storage and session lifetimes.
| Data subject rights fulfillment | **Legal obligation** — GDPR Articles 12-22 |

---

## 6. Where Your Data Is Stored and Transferred

### 6.1 Primary Storage Locations

| System | Data | Location | Jurisdiction |
|--------|------|----------|--------------|
| Firestore (`revlet` project, Native mode) | User profiles, organization metadata, team memberships, audit logs, email metadata | asia-south1 (Mumbai, India) | India |
| Firebase Auth / Analytics / Performance / Crashlytics | Authentication data, UIDs, email, analytics events | Google global infrastructure (not region-selectable) | United States / Global |
| AWS SES / SNS | Email content, sending logs | ap-south-1 (Mumbai, India) | India |
| AWS Amplify Hosting (app.revlet.me) | Application hosting | ap-south-1 (Mumbai, India) | India |
| Stalwart Mail Server (mx.revlet.me) | Email content, mailbox credentials | AWS Mumbai (EC2, ap-south-1) | India |
| Firebase Storage | Administrative archive uploads | Bucket configuration | Deployment dependent |
| Upstash Redis | Queue identifiers, fingerprints, cache and rate limits | Database configuration | Deployment dependent |
| Cloudflare R2 (mail blobs, backups) | Email attachments, backups | APAC (jurisdiction: default) | APAC |
| Cloudflare R2 (build cache) | Build cache (no personal data) | WEUR (no personal data) | EU |
| Cloudflare Turnstile | IP address, verification token | Global edge | Global / US |
| RevenueCat | Organization ID, entitlements, subscription status | United States | United States |

### 6.2 Cross-Border Transfers

Because our customers are worldwide, your personal data may be transferred to and processed in:

- **India (Mumbai)** — Primary storage for Firestore, AWS SES, Amplify, Stalwart mail server
- **United States** — Firebase Auth/Analytics, RevenueCat, Cloudflare edge nodes
- **Global** — Cloudflare edge services and Turnstile

For EU/UK customers, this means your personal data transfers from the EEA/UK to India, the United States, and other jurisdictions. These jurisdictions may not have adequacy decisions from the European Commission or UK Secretary of State.

### 6.3 Transfer Mechanisms

No mechanism confirmed. We have not verified a specific cross-border transfer mechanism for each provider. Processing may take place in countries with different privacy protections.

---

## 7. Third-Party Processors

When you request an import, we also communicate with your selected Google Workspace, Microsoft 365 or IMAP service under the permissions you provide.

We engage the following processors to provide the Service:

| Processor | Purpose | Data Shared | Location |
|-----------|---------|-------------|----------|
| Google Cloud / Firebase | Authentication, Firestore database, analytics, crash reporting | Email, UID, phone, MFA data, usage data | Global (US-based infrastructure) |
| Amazon Web Services (AWS) | Hosting (Amplify), email sending (SES), notifications (SNS), mail server compute (EC2) | Email content, metadata, application logs | ap-south-1 (Mumbai, India) |
| Cloudflare | Edge caching, R2 storage, Turnstile | Email objects, backups, network information | Global / APAC |
| Upstash | Job coordination, caching and rate limits | Identifiers, fingerprints and cached data | Deployment dependent |
| RevenueCat | Subscription management, entitlements | Organization ID, plan status | United States |

**We do not sell or share your personal information with third parties for marketing purposes.** We do not engage in "sale" or "sharing" as defined by the CCPA/CPRA.

---

## 8. Data Retention

### MCP credential retention

Personal tokens expire after 30, 90 or 365 days or remain valid until revoked if no expiry was chosen. OAuth grants last up to 30 days, with one-hour access tokens. Firestore retains spent refresh digests within the grant for replay detection. Revoked records are scheduled for cleanup after 24 hours. Expired records use asynchronous TTL deletion. Redis retains authorization codes for up to 120 seconds and client registrations for up to 365 days.

Admin archive uploads have a seven-day window for starting a migration. Completion with credential purge or cancellation initiates removal of the saved batch credentials and claimed uploads. Pausing or finishing the initial copy keeps credentials available for a later sync. Upload expiry alone does not confirm physical deletion.

Upstash Redis stores queue identifiers and message fingerprints. Pending fingerprint sets expire seven days after their last update and confirmed sets after 90 days. Batch summaries, mappings, checkpoints and errors can remain in the workspace after credentials are removed. Imported mail follows the destination mailbox rules. Source copies and provider permissions remain under your control.

These are default periods where cleanup is enabled. Settings, holds and asynchronous processing can affect deletion times.

We retain personal data only for as long as necessary for the purposes described in this policy. Retention periods by data category:

| Data Category | Retention Period | Notes |
|--------------|-----------------|-------|
| Mail audit logs | 365 days | Configurable via `REVLET_RETENTION_MAIL_AUDIT_LOGS_DAYS` |
| Team audit logs | 365 days | Configurable via `REVLET_RETENTION_TEAM_AUDIT_LOGS_DAYS` |
| Billing processed events | 180 days | Idempotency guard; configurable via `REVLET_RETENTION_BILLING_PROCESSED_EVENTS_DAYS` |
| Quarantined messages | 90 days | No expiry while a Legal Hold applies; configurable via `REVLET_RETENTION_MAIL_QUARANTINE_DAYS` |
| Support tickets | Identifying fields redacted on account erasure | Ticket history may remain |
| Active mailbox content | Organization-controlled | Subject to configured retention policies |
| Deleted mailboxes | Normally 14 days | Recovery window, subject to holds |
| Spam & Trash messages | 14 days | Automatically destroyed after 14 days via JMAP/R2 purge unless a Legal Hold applies; configurable via `REVLET_SPAM_TRASH_RETENTION_DAYS` |
| Ephemeral mail (21-day) | 21 days | Purge disabled by default; enable via `REVLET_ENABLE_EPHEMERAL_PURGE` |
| Erasure logs | Indefinite | Pseudonymous UID hash and counts |
| Rate limiting state | Per-window (TTL) | Hashed keys only, no raw IPs |
| Privacy requests (DSAR) | Until resolved + 30 days | Hashed email, no raw IP |

### Legal Holds

If a Legal Hold is active on your organization or mailbox, quarantine and mailbox data will **not** be purged or expired until the hold is lifted, regardless of the retention periods above.

### Account Deletion

When you delete your personal account:
- Your Firebase Auth identity is disabled and deleted
- Your profile, MFA factors, and org memberships are removed
- We redact identifying fields in support tickets
- Org-owned data (mailboxes, migration records) is retained under your former organization's retention policy

---

## 9. Your Rights

Depending on your jurisdiction, you may have the following rights:

### GDPR / UK GDPR Rights (Articles 15-22)

| Right | Description | How to Exercise |
|-------|-------------|-----------------|
| Access (Art. 15) | Confirm whether we process your data and receive a copy | Email hello@revlet.me |
| Rectification (Art. 16) | Correct inaccurate or incomplete data | Account settings or DSAR |
| Erasure ("right to be forgotten") (Art. 17) | Delete your personal data | Account deletion flow or DSAR |
| Restriction of processing (Art. 18) | Temporarily limit how we use your data | DSAR |
| Data portability (Art. 20) | Receive your data in a machine-readable format | Account export or DSAR |
| Objection (Art. 21) | Object to processing based on legitimate interest | DSAR |
| Withdraw consent (Art. 7(3)) | Withdraw consent for telemetry/analytics | Cookie settings in Account Settings |
| Complaint to supervisory authority | Lodge a complaint with your local data protection authority | Contact your local DPA |

### CCPA/CPRA Rights (California Residents)

| Right | Description |
|-------|-------------|
| Right to know | Know what personal information we collect, use, and disclose |
| Right to delete | Request deletion of your personal information |
| Right to opt-out | Opt-out of sale/sharing (we do not sell or share) |
| Right to non-discrimination | Not be discriminated against for exercising your rights |

**We do not sell or share personal information.** No "Do Not Sell or Share My Personal Information" link is required because we do not engage in sales or sharing as defined by the CCPA/CPRA.

### India DPDP Act, 2023 Rights

| Right | Description |
|-------|-------------|
| Right to access | Request information about your personal data |
| Right to correction and erasure | Correct or erase your personal data |
| Right to grievance redressal | Contact the grievance officer (Shivam Yadav, hello@revlet.me) |
| Right to nominate | Nominate another person to exercise your rights in case of death or incapacity |

### Response Time

We respond to data subject rights requests within **30 days** of receipt, extendable as permitted by applicable law.

---

## 10. Data Subject Rights Requests (DSAR)

To exercise your rights:

1. **Logged-in users:** Use the account settings page to access, export, or delete your personal data.
2. **Other requests** — Email hello@revlet.me with your request and associated email address. The public DSAR endpoint accepts requests subject to bot checks and rate limits. Submission alone does not authorize disclosure or deletion.
3. **Identity verification:** Before acting on any request, we verify that the requester is the data subject or an authorized representative. For logged-in users, verification is through Firebase Auth session matching. For email requests, we may send a confirmation link to the email address on file or request additional identifying information. No data is released or deleted until identity is verified.
4. **Response:** We acknowledge receipt and provide a substantive response within 30 days of receipt, extendable as permitted by applicable law.

---

## 11. Children's Data

The Service is a B2B IT administration tool intended for users aged **18 and older**. We do not knowingly collect personal data from children under 18. If you are under 18, do not create an account. If we become aware that we have collected personal data from a child under 18 without required parental consent, we will delete it promptly.

---

## 12. Security Measures

We implement appropriate technical and organizational measures to protect your personal data:

- **Encryption at rest:** Firestore, AWS SES, and Cloudflare R2 encrypt data at rest by default
- We use HTTPS for the web applications. Encryption during external email delivery depends on the receiving server.
- Saved migration credentials use AES-256-GCM. Migrator callbacks use signed requests with replay checks.
- **Multi-factor authentication:** TOTP, passkeys, and step-up tokens with HMAC-signed verification
- **Rate limiting:** Per-user and per-IP rate limits on sensitive operations
- **Access controls:** Role-based access control (RBAC) with organization-level isolation
- Audit records cover selected administrative and mail events where enabled.
- Access to saved migration credentials is restricted to authorized services.

No security measure is absolute. We cannot guarantee the absolute security of your data.

---

## 13. Data Breach Response

In the event of a personal data breach:

- We will assess the breach and determine the categories of data and number of affected individuals
- Where required by GDPR, we will notify the relevant supervisory authority within **72 hours** of becoming aware
- Where required by India's CERT-In, we will report cyber incidents within **6 hours**
- Where the breach is likely to result in a high risk to your rights and freedoms, we will communicate with affected individuals without undue delay
- We maintain a documented breach response procedure and record all security incidents in an internal incident log

---

## 14. International Transfers — Summary for EU/UK Customers

Your personal data is primarily stored in **India (Mumbai)**. Firebase Authentication and some Google services use global infrastructure (not region-selectable). RevenueCat and Cloudflare are US/global processors.

No mechanism confirmed. We have not verified a specific cross-border transfer mechanism for each provider. Processing may take place in countries with different privacy protections.

---

## 15. Changes to This Policy

We may update this Privacy Policy from time to time. When we make material changes:
- We will update the "Effective Date" and "Version" at the top of this policy
- We will record the new version in our compliance configuration (`TERMS_VERSION`, `PRIVACY_VERSION`)
- Continued use of the Service after changes constitutes acceptance of the revised policy

---

## 16. Contact Us

For questions about this Privacy Policy, data subject rights requests, or privacy concerns:

**Shivam Yadav**  
**Email:** hello@revlet.me (privacy / DSAR / grievance)  
**Also:** hello@revlet.me  
---

## 17. Jurisdictions Covered

This policy addresses the requirements of:
- EU General Data Protection Regulation (GDPR)
- UK General Data Protection Regulation (UK GDPR)
- California Consumer Privacy Act (CCPA) / California Privacy Rights Act (CPRA)
- India Digital Personal Data Protection Act, 2023 (DPDP Act)

Additional regimes (LGPD Brazil, PIPEDA Canada) may apply if we have customers in those jurisdictions.

---

*End of Privacy Policy*
