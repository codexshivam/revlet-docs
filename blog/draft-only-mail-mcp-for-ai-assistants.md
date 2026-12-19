# Draft-Only Mail MCP: Connecting AI Assistants to Business Email Safely

Giving an AI assistant access to company email raises an obvious risk: what stops a prompt injection or model hallucination from emailing a customer or deleting an audit thread?

**RevletMail MCP** ([revlet.me/mail-mcp/](https://revlet.me/mail-mcp/)) solves this at the protocol and organization policy level.

---

## Three Organization Modes

Administrators configure Mail MCP inside **Revlet Admin Center → Email Settings → MCP & Tools** (`https://app.revlet.me/services/email/settings?panel=mcp`) after step-up MFA verification:

1. **`Draft-Only` (Default):** Assistants can search mail, read threads, download attachments, check directory/shared-inbox queues, and stage drafts. Sending (`send_email`, `schedule_send`) and permanent deletion are blocked server-side.
2. **`Allow All`:** Enables sending and triage flag updates—but still requires the user to explicitly grant `mail:send` or `mail:write` scopes during OAuth 2.1 consent or token creation.
3. **`Disabled`:** Blocks every MCP request organization-wide, including previously issued tokens.

---

## Two Ways to Connect

- **Remote Streamable HTTP + OAuth 2.1 (Recommended):** Connect Claude, Cursor, ChatGPT, or compatible clients directly to `https://mail.revlet.me/api/mcp`. Uses dynamic client registration, `S256` PKCE, 1-hour access tokens, and rotating 30-day refresh tokens.
- **Local `stdio` Bridge (`@revlet/mail-mcp`):** For clients expecting a local CLI command (`npx -y @revlet/mail-mcp`), available at [github.com/codexshivam/revletmail-mcp](https://github.com/codexshivam/revletmail-mcp).

Read the full setup reference at [revlet.me/docs/mail-mcp/](https://revlet.me/docs/mail-mcp/).
