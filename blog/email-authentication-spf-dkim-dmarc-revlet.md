# Email Authentication & Implicit TLS on RevletMail (MX, SPF, DKIM, DMARC)

Deliverability and spoofing protection depend on clean DNS authentication and encrypted mail transport. Here is the exact checklist for configuring custom-domain email on **RevletMail**.

---

## 1. External Mail Client Ports (Implicit TLS Only)

All external mail clients connect to **`mx.revlet.me`** using Implicit TLS. Unencrypted or STARTTLS plaintext ports are disabled:

| Protocol | Host | Port | Security |
| :--- | :--- | :--- | :--- |
| **IMAP** | `mx.revlet.me` | **`993`** | Implicit TLS (`SSL/TLS`) |
| **POP3** | `mx.revlet.me` | **`995`** | Implicit TLS (`SSL/TLS`) |
| **SMTP** | `mx.revlet.me` | **`465`** | Implicit TLS (`SSL/TLS`) |

---

## 2. DNS Records Verified in Admin Center

Revlet does not replace your DNS provider—you publish records at your registrar (Cloudflare, Route 53, Namecheap, GoDaddy) and verify them in **Revlet Admin Center → `/services/email/domains`**:

- **MX Record:** Routes inbound mail to Revlet's mail exchangers (`mx.revlet.me`).
- **SPF (`TXT`):** Authorizes outbound mail through Revlet & Amazon SES (`ap-south-1`).
- **DKIM (`TXT` / `CNAME`):** Cryptographically signs every outgoing message with **2048-bit DKIM** keys.
- **DMARC (`TXT`):** Instructs receiving providers how to handle unauthenticated mail and sends aggregate posture reports.

Full DNS and client guides: [Domain Setup](https://revlet.me/docs/domain-setup/) · [IMAP/SMTP Configuration](https://revlet.me/docs/imap-smtp-configuration/).
