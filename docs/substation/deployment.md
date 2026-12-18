# Deployment

> Pre-release: see the [status note](README.md). Names and tags are planned.

## 1. Get an authorization

Ask your Octoway contact for a substation authorization. You will receive:

- an **authorization key** (`OCTO-XXXXX-XXXXX-XXXXX-XXXXX`), shown once, keep it private;
- the **region** of your site, which decides the currency and the payment channels offered:
  - international site: US dollars, with Stripe, PayPal and USDT;
  - China site: Renminbi, with Alipay, WeChat Pay and EPay.

Give Octoway the **domain** you will use and the **public outbound IP address** (or range) of your server. The first activation also registers the address it comes from; later changes go through a change request.

## 2. Run the container

```yaml
# compose.yaml
services:
  substation:
    image: octoway/substation:1
    restart: unless-stopped
    ports:
      - "8080:8080"
    volumes:
      - substation-data:/data
volumes:
  substation-data:
```

```bash
docker compose up -d
```

Everything the site stores lives in `/data`:

| Path | What | Back it up |
| --- | --- | --- |
| `secret.key` | Master key generated at install | **Yes, offline and separate from other backups** |
| `app.db` | SQLite database (absent if you use MySQL) | Yes |
| `bootstrap.json` | Database driver and connection | Yes |
| `backups/` | Automatic backups taken before each upgrade | Optional |
| `uploads/` | Blog images, site images, and creation-center files stored locally | Site images yes, generated files optional |
| `cache/` | Media proxy cache | No, safe to clear |

Only one container may run per authorization. Do not start a second instance against the same volume.

## 3. Reverse proxy and HTTPS

Put your own HTTPS proxy in front and forward to port 8080. Keep the `Host` header and forward the client address (`X-Forwarded-For`).

```nginx
server {
    listen 443 ssl http2;
    server_name api.example.com;
    # ssl_certificate ...;

    client_max_body_size 64m;
    location / {
        proxy_pass http://127.0.0.1:8080;
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_buffering off;          # streaming responses
        proxy_read_timeout 600s;
    }
}
```

## 4. Setup wizard

Open your domain. The wizard has nine steps:

1. **Authorization**: choose the region, paste the authorization key, activate.
2. **Database**: SQLite (default) or MySQL. Use "Test connection" before continuing.
3. **Site**: name, domain, language, default currency display.
4. **Pricing**: your starting markup. You can change it any time, and there is no lower limit.
5. **Administrator**: the first account becomes the **root** administrator. Use a strong password (12+ characters).
6. **Payments**: enable the channels you want; you can finish this later.
7. **Appearance**: brand color, tagline, home page mode.
8. **Email (SMTP)**: needed for password resets and email verification.
9. **Finish**: **back up `secret.key` now.** It encrypts your two-factor secrets and the payment and mail credentials saved in the site. If it is lost they cannot be recovered and must be set up again. It is not inside your database backups.

After the wizard, sign in and turn on two-factor authentication for the root account (a passkey or an authenticator app).

## 5. Verify

1. `GET /healthz` returns `{"status":"ok"}`.
2. The admin console shows the authorization as **active** and the last check-in as a few minutes ago.
3. Create an API key as a test user, top up in your payment sandbox, and send one chat request to your own domain. The charge should equal the model's price on your pricing page.
