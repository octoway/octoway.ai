# Troubleshooting

> Pre-release: see the [status note](README.md).

## Activation

| Symptom | Likely cause | What to do |
| --- | --- | --- |
| "Authorization key is invalid" | Typo, or the key was already replaced | Copy it again; ask your contact to reissue |
| "Not allowed from this address" (403) | The server's outbound IP is not on the allowlist | Send the address shown in the message to Octoway; use a fixed outbound IP |
| "Already running elsewhere" (409) | The authorization is active on another instance | Stop the other instance; if it is gone, ask Octoway to reset the activation. Re-activating issues a new access key for your site and the old one stops working |
| "Region does not match" | The wizard region differs from the authorization | Choose the region the authorization was issued for |
| "Domain does not match" | The first activation binds the domain | Use the same domain, or ask Octoway to rebind |

## While running

| Symptom | Likely cause | What to do |
| --- | --- | --- |
| Users see "service under maintenance" | The authorization is suspended or revoked, or Octoway cannot be reached | The admin console shows the reason; contact Octoway |
| Requests fail with 503 and no top-up prompt | Credit limit reached | Settle the open statement and ask Octoway to restore the limit |
| Requests fail right after you moved servers | New outbound IP | Submit an IP change request |
| Password reset emails never arrive | SMTP is not configured | Set up SMTP; resets fail on purpose when mail cannot be sent |
| Passkeys stopped working | The site's domain changed | Register passkeys again on the new domain |
| Two-factor codes no longer verify after a restore | `secret.key` was not restored with the database | Restore the original `secret.key`; otherwise reset two-factor for users and re-enter payment and mail credentials |
| Payment succeeded but the balance did not change | Notification could not reach your site | Check that your site is reachable over HTTPS from the payment provider; most channels let you resend the notification |
| Admin sign-in is locked | Too many failed attempts | Wait for the lockout to end, or have the root administrator unlock the account |

## Starting over

If the root administrator loses both password and two-factor, run the reset command inside the container (documented with the release) and sign in again; two-factor must then be set up again.

## What to send to support

- Substation version (`GET /version`) and region
- The time of the problem and the request ID shown in the console, if any
- The message exactly as displayed

Never send your authorization key, `secret.key`, API keys or payment credentials.
