# Operations

> Pre-release: see the [status note](README.md).

## Pricing

Your site sells models at **your** prices. A user's price is the model's base price on your account, adjusted by your **markup** and the user's **group ratio**:

- **Markup**: global, per category (chat, image, video, audio, AI tools) or per model. A fixed retail price for one model overrides the markup.
- **Group ratio**: each user group has a ratio (1 = standard, below 1 = discount, above 1 = surcharge). The built-in `default` group can be edited but not renamed or deleted. You can create, edit and delete other groups; deleting a group that still has users asks you to move them first.
- Octoway does not limit how you price. The only rule is that a price cannot be negative.
- Balances are stored in credits: **100 credits = 1 unit of your site's currency**. A price or ratio change affects new requests only, never past charges.
- The models page can be filtered by category (chat, image, video, audio, AI tools); you can list or hide models individually and in bulk.

## Payments

| Region | Channels |
| --- | --- |
| International | Stripe, PayPal, USDT (your own receiving address; the site confirms payments on-chain) |
| China | EPay (Alipay and WeChat), Alipay, WeChat Pay |

Each channel is configured in the admin console. Payment notifications are verified and applied once, so a repeated notification never credits twice. Credentials are stored encrypted with `secret.key`.

Native WeChat in-app (JSAPI) payment is not built in. Inside the WeChat browser, users are asked to open the site in a browser or use a redirect-based channel.

## Users, keys and teams

Users register on your site; the first account is the root administrator. Users create API keys with an optional expiry, budget, model list and IP allowlist. Teams (organizations) share a balance and keys. Admins can adjust balances, disable accounts and reset passwords, and every such action is written to the operation log.

## Content and SEO

- Home page: built-in, Markdown, or an embedded page. Embedded and raw HTML content is sandboxed and only the root administrator can edit it.
- Public pages (home, models, docs, blog, and the `/create` landing page) are rendered on the server so search engines and AI crawlers can read them. The console and admin pages are never indexed.
- Sitemap, `robots.txt`, `llms.txt` and Markdown mirrors of the docs are generated for you. The API documentation is updated automatically from Octoway and shows no prices.

## Storage and the creation center

- Files are stored on the server (`/data/uploads`) by default. You can instead connect your own **R2 or S3-compatible bucket**; the site then writes new files there. When you switch, existing files are **moved automatically** (copy, verify, switch, then remove the old copy after a grace period). Links already published keep working.
- Results returned by models can be **kept at their original address**, **copied in the background** (default), or **copied before the response returns**. Copying before the response is slower, so it is only offered where it makes sense.
- Generated files are kept for **15 days** by default (7 to 90 days). There is no per-user quota; a disk guard stops copying and alerts you when space runs low.
- You may allow users to **bring their own bucket**. Users' files then live in their own bucket and are not deleted by your retention setting.
- A media proxy (`/media/*`) can serve files under your own domain.

## Security

- **Administrators**: two-factor authentication is required by default (authenticator app or passkey). Turning it off is possible but flagged as high risk. Sensitive actions (payment settings, large price changes, role changes, exports, upgrades, allowlist changes, secret download) ask you to confirm again with a passkey, authenticator code or password.
- **Users**: two-factor authentication and passkeys are available and optional. You can choose to recommend them, or require them above a balance or top-up threshold.
- **Passkeys** are bound to your domain. **Changing the domain invalidates all passkeys**; users and admins must register again.
- Sessions, idle timeout, lockouts and password rules are set separately for administrators and users, and the admin console shows a security score with one-click fixes.
- Keep `secret.key` offline and separate from database backups.

## Billing with Octoway

Octoway meters every request on your account. At the start of each month it issues a **statement** for the previous month; you pay it outside the site. The admin console shows:

- your credit limit and how much of it is in use;
- the running estimate for the current month;
- past statements and whether any is overdue.

If you reach the credit limit, new requests are refused and your users see a "service temporarily unavailable" message without any top-up prompt; you are alerted. An overdue statement can lead Octoway to suspend the authorization. Your own sales and margin report is in the admin console and is for reference; **Octoway's statement is the authoritative figure.**

## IP allowlist

Requests to Octoway are accepted only from the addresses on your authorization. To add or change an address, submit a change request in the admin console; it takes effect after Octoway approves it. Rejected requests are listed in your console.

## Backups and upgrades

- Back up `/data/secret.key` offline, plus the database and your compose file. SQLite databases are copied automatically into `/data/backups/` before every upgrade; MySQL has a built-in export.
- Upgrade by pulling the new image and restarting. The container never upgrades itself.
- Pin a minor tag (`octoway/substation:1.4`) if you do not want surprise changes, or `:1` to follow all compatible releases. Watchtower-style automation works but is not built in.
- Versions are announced with notes. A release can be rolled out gradually, and a release marked as a security fix is shown prominently. Very old versions can be required to upgrade.
- Before upgrading the console runs checks: free disk space, a recent backup, `secret.key` backed up, and no storage move in progress. While files are being moved, do not restart or upgrade the container.
- You can go back one version by running the previous image; the database stays compatible.

## Mobile

The site is responsive. Public pages and the user console are designed for phones first; the admin console works on a phone for daily tasks (overview, orders, users, alerts, your account) and recommends a desktop for heavy configuration.
