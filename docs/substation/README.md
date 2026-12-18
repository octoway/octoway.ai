# Octoway Substation

A **substation** is your own branded API and billing site that runs on Octoway. You deploy one Docker container, connect it to Octoway with an authorization key, set your own prices, collect payments from your own users, and settle with Octoway once a month.

> **Status: pre-release.** Substation 1.0.0 is not published yet. These guides describe how it will work so you can plan a deployment; image names and tags below are the planned ones. The release will be announced in the [changelog](../../CHANGELOG.md).

## What you get

- A branded site: home page, model list and pricing page, API documentation, optional blog, user console, and an admin back office.
- Your own users, API keys, balances and orders. Users exist only on your site.
- Your own prices: set a markup per site, per category or per model, and a ratio per user group.
- Your own payment channels (see [Operations](operations.md#payments)).
- The creation center (image, video, music and tools) for your signed-in users, if you turn it on.
- SQLite or MySQL for your data. One container, one instance, no Redis or message queue.

## What Octoway handles

Model access and the models' availability, usage metering, and monthly statements. Your users never see Octoway keys, and your site never holds the credentials used to reach the models.

## How it fits together

```
your users  ->  your substation  ->  Octoway
                 (your domain,        (usage is metered
                  your prices,         to your account and
                  your payments)       settled monthly)
```

## Guides

| Guide | For |
| --- | --- |
| [Deployment](deployment.md) | Getting an authorization, running the container, the setup wizard, reverse proxy and HTTPS |
| [Operations](operations.md) | Pricing, payments, users, content and SEO, storage, security, backups, upgrades |
| [Troubleshooting](troubleshooting.md) | Activation and runtime problems, and what to send to support |

Looking for the API your users call? That is the same API as Octoway, see [Getting started](../getting-started.md), [Tasks](../tasks.md) and [Errors](../errors.md). Point `OCTOWAY_BASE_URL` at your site's domain and use a key created on your site.

## Requirements

- A domain name with HTTPS in front of the container (WebAuthn passkeys and secure cookies need it).
- Docker 20.10+ (Docker Compose, the Baota panel and 1Panel all work through Compose).
- 1 vCPU and 1 GB of memory is enough to start; plan for disk if you keep generated media locally.
- A fixed outbound IP for the server. Octoway only accepts requests from addresses on your authorization's allowlist.
- Not supported: running the binary outside Docker, several instances against one authorization, PostgreSQL.
