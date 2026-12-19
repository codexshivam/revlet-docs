# Revlet — Breach Response Runbook

## Purpose

Defines the process for detecting, assessing, and responding to personal data breaches affecting Revlet Platform.

**Owner:** Shivam Yadav (hello@revlet.me)

---

## Notification Clocks and Triggers

Each notice type has an independent trigger, recipient, and deadline. One notice does not substitute for another.

| Notice | Trigger | Recipient | Deadline |
|--------|---------|-----------|----------|
| CERT-In (India) | Any listed cyber incident noticed or reported to Revlet | CERT-In (cert-in.org.in) | **Within 6 hours** of noticing or being informed |
| Supervisory authority (GDPR/UK GDPR) | Personal data breach likely to result in a risk to rights and freedoms | Relevant EU/UK supervisory authority | **Within 72 hours** of becoming aware |
| Affected data subjects (GDPR/UK GDPR) | Personal data breach likely to result in a **high risk** to rights and freedoms | Affected individuals | **Without undue delay** |
| Affected customer (processor role) | Revlet becomes aware of a personal data breach affecting customer data | The Revlet customer (data controller) | **Without undue delay** |
| India DPDP Act | As prescribed by the Data Protection Board | Data Protection Board | As prescribed |

---

## Detection Signals (automated draft creation)

The following signals trigger an incident **draft** in the `securityIncidents` Firestore collection:

- Spike in MFA lockouts (`mfaLockedUntil` field changes)
- Rate-limit denials (`system/rateLimits` collection writes)
- Bulk export events (multiple `exportPersonalAccountData` calls in short window)

A draft incident does **not** trigger any authority or user notification. Human review is required before any notice is sent.

---

## Response Steps

### Step 1 — Detect

Automated signal or manual report creates incident draft in `securityIncidents` collection with status `draft`.

### Step 2 — Assess (within 4 hours of draft creation)

Owner reviews the draft and determines:

- Categories of personal data affected (email, name, physical address, mail content, MFA secrets, etc.)
- Number of affected data subjects
- Whether Revlet is acting as controller or processor for the affected data
- Whether the breach meets each notice trigger above

### Step 3 — Decide (independent decisions per notice type)

For each applicable trigger, decide independently:

- **CERT-In (6 hours):** Is this a listed cyber incident under CERT-In directions? If yes → notify within 6 hours.
- **Supervisory authority (72 hours):** Is the breach likely to result in a risk to rights and freedoms? If yes → notify within 72 hours.
- **Affected users (high risk):** Is the breach likely to result in a high risk to rights and freedoms? If yes → notify without undue delay.
- **Affected customer (processor):** Does the breach affect customer personal data? If yes → notify customer without undue delay.

### Step 4 — Notify

Draft notification using approved template. Owner approves before sending. Record notification timestamp in the incident doc.

### Step 5 — Remediate

Contain, eradicate, recover.

### Step 6 — Document

Record all actions, timestamps, decisions, and notifications in the incident doc.

---

## Templates

Agent drafts notification templates; owner approves before use.

---

## Data Processor Contacts

| Processor | Contact |
|-----------|---------|
| Google Cloud / Firebase | Google Cloud Console → Privacy / Data processing |
| AWS (Amplify, SES, SNS) | AWS Artifact |
| Cloudflare | Cloudflare dashboard → Legal |
| RevenueCat | RevenueCat support |

No specific cross-border transfer mechanism (such as Standard Contractual Clauses or an adequacy decision) has been confirmed for any processor. Data may be transferred to jurisdictions without adequacy decisions.

---

## Data Location Reference

| System | Location |
|--------|----------|
| Firestore (`revlet` project) | asia-south1 (Mumbai, India) |
| Firebase Auth / Analytics | Google global infrastructure (not region-selectable) |
| AWS SES / SNS | ap-south-1 (Mumbai, India) |
| App hosting (Amplify) | ap-south1 (Mumbai, India) |
| Stalwart mail server | AWS Mumbai (13.126.43.133) → ap-south-1 |
| Cloudflare R2 (mail blobs) | APAC |
| Cloudflare R2 (build cache) | WEUR (no personal data) |

---

## Escalation

The owner is the sole point of contact for breach response. There is no designated backup owner.

---

*End of Breach Response Runbook*
