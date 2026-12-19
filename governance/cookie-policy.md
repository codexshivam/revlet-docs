# Revlet Platform — Cookie Policy

**Effective Date:** December 5, 2026  
**Version:** 2026-12-17  
**Last Updated:** December 17, 2026

---

## Scope and defaults

Revlet operates the website (revlet.me), the Admin Center (app.revlet.me), RevletMail (mail.revlet.me) and Revlet Migrator, the background service for organization mail transfers. Cookies are small records the browser can send back to a site. Local storage, session storage and IndexedDB hold preferences, account state and cached data on the device. HttpOnly restricts script access to a cookie. It does not protect all other browser storage.

The website diagnostic preference is off by default on revlet.me. Firebase Analytics, Performance Monitoring and Crashlytics are enabled by default in the Admin Center and RevletMail. Each site stores a separate choice in this browser. Change the website preference in your browser settings (see [How do I remove local data?](#how-do-i-remove-local-data)), the Admin Center preference in Account Settings and the webmail preference in Mail Settings.

## Browser storage inventory

| Name | Mechanism | Site | Category | Purpose | Duration |
|---|---|---|---|---|---|
| `__Host-revlet_mfa_session` | HttpOnly cookie | app.revlet.me | Security | Records a verified second factor for an administrator. The legacy name is revlet_mfa_session. | Up to 14 days |
| `revlet_session_hint` | Browser cookie | app.revlet.me | Navigation | Helps select the sign-in screen. This flag alone cannot authorize access. | Up to 30 days |
| `Firebase Authentication` | Browser storage | app.revlet.me | Sign-in | Maintains sign-in and refresh state for your administrator account. | Depends on sign-in persistence and sign-out |
| `revlet_active_org:<uid> and revlet_mfa_verified_uid` | Session storage | app.revlet.me | Navigation | Remembers workspace selection and verification state in the current tab. | Tab session or until cleared |
| `__Host-revlet_mail_session` | HttpOnly cookie | mail.revlet.me | Sign-in | Encrypted webmail session with account, email, organization, role and verification details. The legacy name is revlet_mail_session. | 24 hours per issue, 10 minutes while MFA is pending |
| `revlet_mail_stepup` | HttpOnly cookie | mail.revlet.me | Security | Confirms recent identity verification for sensitive mailbox actions. | 10 minutes |
| `revletmail_mfa_trusted` | HttpOnly cookie | mail.revlet.me | Security | Recognizes a trusted browser after successful verification. | Up to 7 days |
| `revletmail_cache_v2` | IndexedDB | mail.revlet.me | Mailbox cache | Stores mailbox snapshots by organization, account and folder. Older snapshots may remain on disk after the app stops using them. | Reused for up to 24 hours. Sign-out requests cleanup. |
| `revlet_* and revletmail_*` | Local and session storage | mail.revlet.me | Preferences | Stores settings, signatures, snippets and synchronization state. | Tab session or until removed |
| `revlet_cookie_preferences_v1` | Local storage | Each site separately | Privacy choices | Records the local preference and when it was saved. Blocking storage may prevent the browser from remembering your choice. | Until changed or cleared |
| `Firebase diagnostics` | SDK cookies and browser storage | app.revlet.me and mail.revlet.me | Diagnostics | Analytics, Performance Monitoring and Crashlytics may store identifiers, event state and diagnostic reports. | Varies by SDK and browser settings |

## Does Revlet use advertising cookies?

We do not use advertising pixels or cross-site behavioral advertising cookies.

## What data do diagnostics use?

Diagnostics can include page and feature events, browser and device information, timing, error details and identifiers. The Admin Center can associate events with your Firebase user ID. The Admin Center setting controls Analytics and Performance Monitoring. Crashlytics can still record errors after you opt out. Changing a preference does not erase earlier reports or disable security logs.

## How do I remove local data?

Sign out, then clear site data for each hostname in your browser, especially on shared devices. Clearing preferences restores defaults, including application diagnostics. Blocking essential storage may prevent sign-in. Removing local data does not delete your server mailbox.

## Does Revlet Migrator set cookies?

Revlet Migrator runs on the server and does not set browser cookies. The migration wizard uses the Admin Center session. A source provider may use its own cookies during sign-in.

## Which other providers are involved?

Cloudflare Turnstile may process browser and network signals for bot detection. RevenueCat and checkout providers may use browser storage for subscription and payment flows. Provider retention varies. Processing may occur outside your country. No mechanism confirmed. We have not verified a specific cross-border transfer mechanism for each provider. Processing may take place in countries with different privacy protections.

## Updates and contact

We update the date and version above when this policy changes. We announce material changes through the service. See the [Privacy Policy](https://revlet.me/privacy/) for privacy requests.

Revlet Platform — Contact: hello@revlet.me.
