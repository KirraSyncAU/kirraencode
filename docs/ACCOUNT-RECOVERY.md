# Account & password recovery — KirraEncode

KirraEncode has no separate app password: access is protected by **KirraNAS Gatekeeper** with one KirraNAS login (SSO) and per-app allow/deny ACLs. There is **no backdoor and no default/master password**.

## If you forget your KirraNAS password

1. **Recovery codes** — at setup you were shown 10 one-use recovery codes in an in-app modal (copy / download / print, with a saved-securely tick). On the sign-in screen choose **Forgot password**, enter a recovery code, set a new password (show/hide 👁 + strength meter), then save the new codes — the old set stops working.
2. **Two-factor authentication (TOTP)** — if set up in Settings → Account security, a valid 2FA/backup code can reset the password. Lost phone? Use a backup code, then set up 2FA again.
3. **NAS admin reset** — another KirraNAS admin can reset your password from the NAS portal; you must change the temporary password at next sign-in.
4. **Owner console recovery** — with physical/console/SSH access to your own NAS, use the KirraNAS console reset or a timed, one-use USB/share reset file as documented in the KirraNAS guide.
5. **Nothing set up and no physical access = no reset, by design.** That is what stops anyone else getting in.

## Protection

- Failed sign-ins trigger lockout (cooling-off that grows with repeated failures).
- Password resets clear existing sessions and are audit-logged (who, when, which method).
- Never share recovery codes in chat, screenshots or email — regenerate them immediately if they are ever shown.

*Security first: KirraEncode follows the KirraSyncAU Build SOP, aligned with the ACSC Essential Eight — secure sign-in, MFA, least privilege, patching, backups and audit logging (design standard, not formal ACSC certification).*
