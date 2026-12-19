# Group Mails & Moderated Distribution Lists

> Official guide synced from **[revlet.me/docs/group-mails/](https://revlet.me/docs/group-mails/)** (canonical source).

Route department announcements and internal distribution lists (engineering@, leadership@, admissions@) with sender policies, moderation, and member privacy.

- **Category:** Team Mail
- **Canonical Guide:** [https://revlet.me/docs/group-mails/](https://revlet.me/docs/group-mails/)

---

## Personal Alias vs. Shared Inbox vs. Group Mail

All three address types are unlimited on every Revlet workspace plan (aliases are capped at 25 per user on Standard and unlimited on Pro).

## Configure sender policies & moderation

Create Group Mails inside Revlet Admin Center (app.revlet.me), add member mailboxes or nested departments, and set a posting policy so only authorized senders can email the whole team.

- Admins Only: Ideal for all-hands announcement lists such as announcements@ or all@.
- Organization Members Only: Blocks external spam and spoofing while letting employees email engineering@ or ops@.
- External / Public Senders: Use when vendors, applicants, or partners need to reach a committee (pair with DMARC alignment and moderation).
- Member Privacy: External senders address only the group address — individual member addresses are never exposed in headers.

## Membership updates & offboarding

When someone joins a team, add them to the Group Mail once in Admin Center so they immediately receive future announcements and calendar invites. When someone departs, suspending their account automatically removes them from every Group Mail and Shared Inbox without leaving stale forwarding rules behind.

- Bulk onboarding: Import team rosters and memberships via CSV inside Admin Center.
- Troubleshooting missing group mail: Check the member's Spam/Junk filter, verify their status is Active, and confirm the sender passes the group's posting policy.
- Need everyone to see who replied? Switch that address to a Shared Inbox so replies stay in one shared thread.
