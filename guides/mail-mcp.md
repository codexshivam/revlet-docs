# Draft-Only Mail MCP Guide (Claude, Cursor & AI Agents)

> Official guide synced with **[revlet.me/docs/mail-mcp/](https://revlet.me/docs/mail-mcp/)** (canonical source) and [`github.com/codexshivam/revletmail-mcp`](https://github.com/codexshivam/revletmail-mcp).

RevletMail hosts a stateless **Streamable HTTP Model Context Protocol (MCP)** server at **`https://mail.revlet.me/api/mcp`**, paired with an optional zero-dependency local `stdio` bridge (**`@revlet/mail-mcp`**, Node 22+).

```mermaid
flowchart LR
  AI["Claude / Cursor / ChatGPT"] -->|"OAuth 2.1 + PKCE or Bearer"| MCP["mail.revlet.me/api/mcp"]
  AI -->|"Optional stdio"| Bridge["@revlet/mail-mcp (Local)"]
  Bridge -->|"HTTPS Origin-Locked"| MCP
  MCP -->|"Policy Check"| Pol{"Org Policy"}
  Pol -->|"Draft-Only (Default)"| Draft["Read · Search · Stage Drafts"]
  Pol -->|"Allow All + Scope"| Send["Send / Schedule / Triage"]
  Pol -->|"Disabled"| Block["403 Blocked"]
```

---

## 1. Connection Methods

| Method | Transport | Best For |
| :--- | :--- | :--- |
| **OAuth 2.1 (Recommended)** | Streamable HTTP + Dynamic Client Registration + `S256` PKCE | Web and desktop AI assistants supporting remote OAuth MCP |
| **Personal Bearer Token** | Streamable HTTP (`Authorization: Bearer ...`) | Clients accepting custom HTTP headers or scripted agents |
| **Local `stdio` Bridge (`@revlet/mail-mcp`)** | Local Node 22+ `stdio` → origin-locked HTTPS proxy | CLI tools and desktop clients requiring local `stdio` servers |

- **OAuth Discovery Endpoints:**
  - `https://mail.revlet.me/.well-known/oauth-protected-resource/api/mcp`
  - `https://mail.revlet.me/.well-known/oauth-authorization-server`
- **Access & Refresh Lifetimes:** OAuth access tokens last **1 hour**; rotating refresh tokens renew for up to **30 days**. Personal tokens support **30**, **90** (default), **365** days, or no expiry (max **20** active credentials per mailbox), stored strictly as SHA-256 digests.

---

## 2. Organization Policy (`Draft-Only` Default)

Organization and Security Admins manage Mail MCP under **Revlet Admin Center → Email Settings → MCP & Tools** (`https://app.revlet.me/services/email/settings?panel=mcp`) after step-up MFA verification:

| Mode | Effective Behavior |
| :--- | :--- |
| **`Draft-Only` (Default)** | Permits granted read, draft, directory, and shared inbox reads/drafts. Blocks sending, scheduling, and flag/folder mutations (`mail:send`, `mail:write`). |
| **`Allow All`** | Enables every scope individually granted to a token. Shared-inbox roles, sender grants, DLP rules, Quarantine, and workspace send quotas still apply. |
| **`Disabled`** | Blocks all MCP requests and new token/OAuth issuance immediately. Users can still revoke existing credentials. |

Permanent message deletion and purge actions do **not** exist in Mail MCP under any policy mode.

---

## 3. Client Configuration Examples

### A. Remote Streamable HTTP (Bearer Token — Cursor, Claude, Windsurf)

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

### B. Local `stdio` Bridge (`@revlet/mail-mcp`, Node 22+)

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

> The bridge rejects HTTP redirects and refuses to forward credentials to any origin other than `https://mail.revlet.me` (or loopback HTTP when `REVLETMAIL_MCP_URL=http://localhost:9003/api/mcp` is set for local development).

---

## 4. Code Examples (JSON-RPC `curl` & TypeScript SDK)

### A. Initialize & Search Unread Inbox (`curl`)

```bash
# 1. Initialize MCP session
curl -sS -X POST https://mail.revlet.me/api/mcp \
  -H "Authorization: Bearer $REVLETMAIL_API_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{
    "jsonrpc": "2.0",
    "id": 1,
    "method": "initialize",
    "params": {
      "protocolVersion": "2025-03-26",
      "capabilities": {},
      "clientInfo": { "name": "revlet-docs-cli", "version": "1.0.0" }
    }
  }'

# 2. Call search_emails (requires mail:read)
curl -sS -X POST https://mail.revlet.me/api/mcp \
  -H "Authorization: Bearer $REVLETMAIL_API_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{
    "jsonrpc": "2.0",
    "id": 2,
    "method": "tools/call",
    "params": {
      "name": "search_emails",
      "arguments": { "query": "in:inbox is:unread", "limit": 10, "offset": 0 }
    }
  }'
```

### B. Stage a Threaded Reply Draft via TypeScript (`@modelcontextprotocol/sdk`)

```ts
import { Client } from '@modelcontextprotocol/sdk/client/index.js';
import { StreamableHTTPClientTransport } from '@modelcontextprotocol/sdk/client/streamableHttp.js';

const transport = new StreamableHTTPClientTransport(
  new URL('https://mail.revlet.me/api/mcp'),
  {
    requestInit: {
      headers: { Authorization: `Bearer ${process.env.REVLETMAIL_API_TOKEN}` },
    },
  }
);

const client = new Client({ name: 'revlet-triage-worker', version: '1.0.0' });
await client.connect(transport);

// 1. Check unread shared inbox queue (requires mail:shared)
const queue = await client.callTool({
  name: 'get_shared_inbox_queue',
  arguments: { inbox: 'support@yourdomain.com', unread: true, limit: 5, offset: 0 },
});
console.log('Queue:', queue.structuredContent);

// 2. Stage a reply draft for human review (requires mail:draft)
const draft = await client.callTool({
  name: 'create_draft',
  arguments: {
    to: ['customer@example.com'],
    fromEmail: 'support@yourdomain.com',
    subject: 'Re: Domain verification status',
    bodyText: 'Hi there,\n\nWe checked your MX and DKIM records and verified your domain.\n',
    replyToId: 'msg_12345',
    includeSignature: true,
  },
});
console.log('Draft saved:', draft.structuredContent);

// 3. Inspect remaining daily/monthly quota resource
const quota = await client.readResource({ uri: 'revletmail://quota' });
console.log('Quota:', quota.contents);

await client.close();
```

---

## 5. Complete Reference: 6 Scopes, 12 Tools, Prompts & Resources

New tokens default to **`mail:read`**, **`mail:draft`**, and **`mail:directory`**.

| Scope | Tool | Exact Arguments |
| :--- | :--- | :--- |
| `mail:read` | `search_emails` | `query` (default `'in:inbox'`, max 2048), `limit` (1–50, default 15), `offset` |
| `mail:read` | `get_thread` | `threadId`, `offset` (returns up to 20 messages + attachments) |
| `mail:read` | `get_attachment` | `emailId`, `blobId`, `extractText` (`boolean`, PDF/TXT/CSV/JSON up to 1 MiB, max 20 PDF pages / 24,000 chars) |
| `mail:read` | `list_folders` | *(none)* — lists folders with unread and total counts |
| `mail:draft` | `create_draft` | `to[]`, `subject`, `bodyText` (max 64,000 chars), optional `cc[]`, `bcc[]`, `fromEmail`, `replyToId`, `includeSignature` |
| `mail:directory` | `search_directory` | `query` (1–254 chars) — returns up to 30 matching org members, aliases, and groups |
| `mail:shared` | `list_shared_inboxes` | *(none)* — lists delegated shared inboxes (`READ_ONLY`, `SEND_AS`, `FULL_ACCESS`) |
| `mail:shared` | `get_shared_inbox_queue` | `inbox`, `unread` (default `true`), `limit`, `offset` |
| `mail:write` | `update_email_flags` | `emailId`, `action` (`read` \| `unread` \| `star` \| `unstar` \| `archive` \| `move`), optional `folder` (`inbox` \| `archive` \| `spam` \| `trash`) |
| `mail:write` | `bulk_triage` | `emailIds[]` (1–50), `action` (`read` \| `archive` \| `move`), optional `folder` |
| `mail:send` | `send_email` | Same as `create_draft` + optional `submissionId` (retry deduplication). Blocked in `Draft-Only`. |
| `mail:send` | `schedule_send` | Same as `send_email` + `sendAt` (ISO-8601 UTC ending in `Z`). Blocked in `Draft-Only`. |

- **Built-in Prompts:** `triage-inbox`, `draft-support-reply`, `daily-briefing`
- **Built-in Resources:** `revletmail://folders` (`mail:read`), `revletmail://shared-inboxes` (`mail:shared`), `revletmail://quota` (`plan`, `dailyRemaining`, `monthlyRemaining`)
- **Search Syntax:** `in:inbox is:unread from:alex@example.com`, `subject:"project update" after:2026-10-01 before:2026-10-31`, `is:flagged has:attachment`, `filename:"report.pdf"`
- **Prompt-Injection Boundary:** Tool responses include `trust: "untrusted_external_email"` and `<external_email>` wrappers; message bodies are capped at 12,000 characters.

---

## 6. Rate Limits & Troubleshooting

Hosted MCP enforces **60 requests/min per token** and **300 requests/min per IP** (OAuth endpoints: 20/min per IP; Settings: 20/min per mailbox) with a **128 KiB** JSON-RPC request body limit.

| Status / Symptom | Resolution |
| :--- | :--- |
| `HTTP 401 Unauthorized` | Verify `Authorization: Bearer ...`, token expiry/revocation, or active mailbox status. |
| `HTTP 403` / scope error | Confirm org policy allows the action (not `Disabled` or `Draft-Only` for send/write), check token scopes and live shared-inbox delegation. |
| `HTTP 405 Method Not Allowed` | Do not open `/api/mcp` directly in a browser; connect via an MCP client using Streamable HTTP `POST`. |
| `HTTP 413 Payload Too Large` | Trim message body or arguments under the `128 KiB` request cap. |
| `HTTP 429 Too Many Requests` | Honor `Retry-After` and read `revletmail://quota` to distinguish API rate limits from daily/monthly send allowances. |
| Missing PDF text | Scanned image-only PDFs or files exceeding `1 MiB` / `20` pages cannot be text-extracted; open them directly in [RevletMail](https://mail.revlet.me). |
