# Revlet Platform — Data Processing Agreement (DPA)

**Effective Date:** December 5, 2026  
**Version:** 2026-12-17  
**Last Updated:** December 5, 2026

---

## 1. Parties

**Data Controller:** The Customer / Organization using the Revlet Platform  
**Data Processor:** Shivam Yadav (sole proprietor operating Revlet Platform)  
**Contact:** hello@revlet.me

---

## 2. Scope and Purpose

This Data Processing Agreement (DPA) governs the processing of personal data by Revlet ("Processor") on behalf of the Customer ("Controller") in connection with the provision of the Revlet Platform Service ("Service"), as described in the Terms of Service and Privacy Policy.

The Service provides custom-domain business email, DNS management, shared team mailboxes, and organization access controls.

---

## 3. Definitions

Terms used in this DPA have the same meanings as in the EU General Data Protection Regulation (GDPR), the UK GDPR, and the India Digital Personal Data Protection Act, 2023 (DPDP Act), including "personal data," "processing," "controller," "processor," "data subject," and "supervisory authority."

---

## 4. Processing Details

### 4.1 Subject Matter and Duration

| Element | Description |
|---------|-------------|
| Subject matter | Hosting, processing, transmission, and storage of personal data related to email, DNS, team management, and billing |
| Duration | For the duration of the Customer's subscription to the Service |
| Nature of processing | Collection, recording, organization, structuring, storage, adaptation, retrieval, use, disclosure by transmission, dissemination, alignment, restriction, erasure, or destruction |
| Purpose | Provision of the Service as described in the Terms of Service |
| Type of personal data | Identity data, contact data, authentication data, email content and metadata, organization metadata, technical data, usage data |
| Categories of data subjects | Organization owners, team members, mailbox users, support contacts |

### 4.2 Data Categories Processed by Revlet

| Category | Examples | Processing Activity |
|----------|----------|---------------------|
| Identity data | Name, email address | Account creation, authentication, communication |
| Authentication data | Hashed password, MFA tokens, session tokens | Secure login, session management |
| Contact data | Physical address (optional) | Account recovery, billing, support |
| Email content | Message body, attachments, headers | Message delivery, storage, DLP scanning |
| Email metadata | Sender, recipients, subject, timestamps | Routing, delivery tracking, audit logging |
| Organization data | Organization name, domain, contact details | Workspace provisioning, DNS management |
| Technical data | IP address, browser type, device information | Security, fraud prevention, diagnostics |
| Usage data | Pages visited, features used | Service improvement, diagnostics |

---

## 5. Processor Obligations

### 5.1 Processing Only on Documented Instructions

The Processor shall process personal data only on the documented instructions of the Controller, including with regard to transfers of personal data to a third country or international organization, unless required to do so by Union or Member State law to which the Processor is subject. In such a case, the Processor shall inform the Controller of that legal requirement before processing, unless that law prohibits such information on important grounds of public interest.

### 5.2 Confidentiality

The Processor shall ensure that persons authorized to process personal data have committed themselves to confidentiality or are under an appropriate statutory obligation of confidentiality.

### 5.3 Security of Processing

Taking into account the state of the art, the costs of implementation, and the nature, scope, context, and purposes of processing, as well as the risk of varying likelihood and severity for the rights and freedoms of natural persons, the Processor shall implement appropriate technical and organizational measures to ensure a level of security appropriate to the risk, including:

| Measure | Implementation |
|---------|---------------|
| Encryption at rest | Firestore, AWS SES, Cloudflare R2 encrypt data at rest by default |
| Encryption in transit | TLS 1.2+ for all data transmission; AWS SES uses TLS |
| Application-level encryption | Cloudflare Scoped API Tokens encrypted with AES-256-GCM using dedicated key |
| Multi-factor authentication | TOTP, passkeys, and step-up tokens with HMAC-signed verification |
| Rate limiting | Per-user and per-IP rate limits on sensitive operations |
| Access controls | Role-based access control (RBAC) with organization-level isolation |
| Audit logging | All data mutations logged with actor, context, and timestamp |
| Credential management | Server-side secrets only; no secrets exposed to clients |

### 5.4 Sub-processors

The Processor engages the following sub-processors:

| Sub-processor | Purpose | Location |
|---------------|---------|----------|
| Google Cloud / Firebase | Authentication, Firestore database, analytics | Global infrastructure |
| AWS (Amplify, SES, SNS, EC2) | Hosting, email sending, notifications | ap-south-1 (Mumbai, India) |
| Cloudflare (DNS, R2, Turnstile) | DNS management, edge caching, R2 storage, bot detection | Global edge |
| RevenueCat | Subscription management, entitlements | United States |

No specific cross-border transfer mechanism (such as Standard Contractual Clauses or an adequacy decision) has been confirmed for any sub-processor. Data may be transferred to jurisdictions without adequacy decisions. You should review each sub-processor's own terms to understand their data protection commitments.

The Processor shall:

- Not engage any new sub-processor without prior written authorization from the Controller (general written authorization may be given with a list of current sub-processors)
- Enter into a written agreement with each sub-processor imposing the same data protection obligations as set out in this DPA
- Remain fully liable to the Controller for the performance of its sub-processors' obligations

### 5.5 Data Subject Rights

Taking into account the nature of the processing, the Processor shall assist the Controller by appropriate technical and organizational measures, insofar as this is possible, for the fulfillment of the Controller's obligation to respond to requests for exercising the data subject's rights under data protection laws.

The Processor provides:

- Personal data export (`exportPersonalAccountData`)
- Personal data deletion (`deletePersonalAccount`)
- Support ticket anonymization on erasure
- DSAR intake endpoint (`/api/privacy/dsar`)

### 5.6 Breach Notification

The Processor shall notify the Controller without undue delay after becoming aware of a personal data breach. The Processor maintains a breach response runbook (`docs/breach-response.md`) and records incidents in a `securityIncidents` collection.

Notification clocks:

- GDPR supervisory authority: 72 hours
- India CERT-In: 6 hours

### 5.7 Data Protection Impact Assessment and Prior Consultation

The Processor shall assist the Controller in ensuring compliance with data protection impact assessment and prior consultation obligations.

### 5.8 Deletion or Return of Personal Data

Taking into account the nature of the processing, the Processor shall, at the choice of the Controller, delete or return all personal data to the Controller after the end of the provision of services relating to processing, and delete existing copies, unless Union or Member State law requires storage of the personal data.

---

## 6. International Transfers

### 6.1 Transfer Locations

| System | Location | Jurisdiction |
|--------|----------|--------------|
| Firestore (`revlet` project) | asia-south1 (Mumbai, India) | India |
| Firebase Auth / Analytics / Performance | Google global infrastructure | US / Global |
| AWS SES / SNS / Amplify / EC2 | ap-south-1 (Mumbai, India) | India |
| Stalwart Mail Server | AWS Mumbai (EC2) | India |
| Cloudflare R2 / Turnstile | Global edge | Global / US |
| RevenueCat | United States | US |

### 6.2 Transfer Mechanisms

No specific cross-border transfer mechanism (such as Standard Contractual Clauses or an adequacy decision) has been confirmed for any transfer. Data may be transferred to jurisdictions without adequacy decisions.

---

## 7. Audit and Inspection

The Processor shall make available to the Controller all information necessary to demonstrate compliance with this DPA and allow for and contribute to audits, including inspections, conducted by the Controller or another auditor mandated by the Controller.

Audit requests shall be made in writing with reasonable notice, and shall not disrupt the Processor's normal operations more than necessary.

---

## 8. Liability

The Processor's liability for breach of this DPA is subject to the limitation of liability set out in the Terms of Service, except that nothing in this DPA excludes or limits liability for:

- Breach of data protection obligations
- Failure to notify the Controller of a personal data breach
- Unauthorized processing outside the Controller's instructions

---

## 9. Term and Termination

This DPA remains in effect for the duration of the Service subscription. Upon termination:

- The Processor shall delete or return all personal data to the Controller at the Controller's choice
- The Processor shall delete existing copies unless retention is required by law
- Audit logs and erasure receipts may be retained in anonymized form

---

## 10. Governing Law

This DPA shall be governed by the laws of Punjab, India, without regard to conflict of law principles.

---

## 11. Contact

**Processor contact:** hello@revlet.me  
---

*End of Data Processing Agreement*
