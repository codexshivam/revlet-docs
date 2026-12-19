# Trust & Compliance Overview

Revlet publishes its security architecture, data retention schedule, and privacy commitments openly at **[revlet.me/trust/](https://revlet.me/trust/)**.

---

## Core Security Pillars

1. **Multi-Tenant Isolation & RBAC**
   Every organization operates inside a strict tenant boundary with server-verified role-based access control, hardware WebAuthn passkeys, TOTP MFA, and 5-minute step-up verification for sensitive operations (migrations, credential resets, MCP policy changes).

2. **Implicit TLS & Email Authentication**
   All webmail, IMAP (`993`), POP3 (`995`), and SMTP (`465`) traffic enforces Implicit TLS on `mx.revlet.me` with plaintext ports disabled. Outbound delivery routes through Amazon SES (`ap-south-1`) with SPF, 2048-bit DKIM, and DMARC alignment.

3. **Draft-Only AI Boundary (Mail MCP)**
   Organizations default to **`Draft-Only`** Mail MCP mode: AI assistants can search, read, and prepare drafts, while autonomous sending and permanent message deletion remain blocked unless an organization administrator explicitly enables `Allow All` and the user grants send scope.

4. **Compliance, Retention & Auditability**
   RevletMail Pro includes purge-blocking Legal Holds, header-intact eDiscovery exports, outbound DLP rules with 90-day Quarantine, 365-day immutable SIEM audit logs, and a 14-day mailbox recovery window.

---

## Published Documents

| Document | Scope |
| :--- | :--- |
| [Security Whitepaper](../security/security-whitepaper.md) | Cryptography, authentication, multi-tenant isolation, API protections, and incident response |
| [Data Map](../governance/data-map.md) | Sub-processors, data flows, and storage locations |
| [Data Processing Agreement](../governance/data-processing-agreement.md) | Controller/processor commitments and safeguards |
| [Data Retention Schedule](../governance/data-retention-schedule.md) | Retention and purge timelines across mail, logs, and backups |
| [Breach Response Policy](../governance/breach-response.md) | Detection, containment, and customer notification timelines |
| [Privacy Policy](../governance/privacy-policy.md) | Personal data processing and DSAR rights |
| [Terms of Services](../governance/terms-of-service.md) | Workspace terms and acceptable use |
| [Cookie Policy](../governance/cookie-policy.md) | Strictly necessary session cookies |
| [Refund Policy](../governance/refund-policy.md) | Cancellation and 14-day recovery terms |

For security inquiries or coordinated vulnerability reports, email **`hello@revlet.me`**.
