# Mail MCP Integration Guide

RevletMail hosts a remote **Streamable HTTP MCP server** at **`https://mail.revlet.me/api/mcp`**, with an optional zero-dependency local `stdio` bridge (`@revlet/mail-mcp`) available at [github.com/codexshivam/revletmail-mcp](https://github.com/codexshivam/revletmail-mcp).

Full step-by-step setup instructions live at **[revlet.me/docs/mail-mcp/](https://revlet.me/docs/mail-mcp/)**.

---

## 1. Organization Policy (`Draft-Only` Default)

Organization and security administrators control Mail MCP access in **Revlet Admin Center → Email Settings → MCP & Tools** (`https://app.revlet.me/services/email/settings?panel=mcp`) after step-up MFA verification:

- **`Draft-Only` (Default):** AI assistants can search mail, read threads, view attachments, inspect directory/shared-inbox queues, and create drafts—sending and permanent deletion are blocked.
- **`Allow All`:** Enables sending (`mail:send`) and flag/triage changes (`mail:write`) only when the user explicitly grants those scopes.
- **`Disabled`:** Blocks all MCP requests and revokes credential issuance organization-wide.

---

## 2. Connecting via OAuth 2.1 or Bearer Token

- **OAuth 2.1 (Recommended):** Point your client to `https://mail.revlet.me/api/mcp` using dynamic client registration, `resource`, and `S256` PKCE. Access tokens last 1 hour with rotating 30-day refresh tokens.
- **Scoped Bearer Token:** Issue a personal token in **RevletMail → Settings → API & MCP** (`https://mail.revlet.me/mail/inbox?settings=mcp`):

```json
{
  "mcpServers": {
    "revletmail": {
      "url": "https://mail.revlet.me/api/mcp",
      "headers": {
        "Authorization": "Bearer rv_mcp_your_token_here"
      }
    }
  }
}
```

- **Local `stdio` Bridge (`@revlet/mail-mcp`, Node 22+):**

```json
{
  "mcpServers": {
    "revletmail": {
      "command": "npx",
      "args": ["-y", "@revlet/mail-mcp"],
      "env": {
        "REVLETMAIL_API_TOKEN": "rv_mcp_your_token_here"
      }
    }
  }
}
```

The bridge rejects HTTP redirects and refuses to send credentials to any origin other than `https://mail.revlet.me` (or loopback HTTP for local development).
