# The leads portal (only if the settings name a Leads portal)

Open this file only when the developer's settings or profile name a Leads portal. Without one, leads go by email (with
their attribution) and, on WordPress, CFDB7; there is no portal step, and nothing here is built. The rule itself is
convert-to-wordpress's `references/forms-email.md` > The leads portal (0.10.2 or later); the portal's address comes
from the developer's profile or the task, never from this skill.

## WordPress

- **Theme Settings:** the kit's Leads portal group (the field builder writes it when the profile names a portal; keep
  it when the example spec is replaced): the kit's `references/build.md` > ACF: JSON, the builder, sync, Theme Settings (0.9.12 or later).
- **Phase 3:** the kit's rule as it is: its sender posts each lead form whether the email went out or failed, the
  code is in from this phase, and it is off locally and on staging. The address and password always live in Theme
  Settings > Leads portal (administrators only, seeded empty, pasted on live; wp-config constants win when defined).
- **Live:** the leads portal on every lead form (the project in the portal admin, the address and password pasted
  into Theme Settings > Leads portal on live, the kit's `scripts/report/leads-check.py --site` check, then one TEST
  lead per form in the portal).

## Next.js

A server-only `sendLead()` in `src/lib/leads.ts` (`import 'server-only'`), called from the lead route **whether the
mail succeeded or failed**, once per submission:
- `POST` JSON to `process.env.LEADS_ENDPOINT` with `Authorization: Bearer ${process.env.LEADS_WRITE_KEY}`: `form`
  (the form's name), a unique `idempotency_key` (`crypto.randomUUID()`), the posted fields, `source_url`,
  `ip_address` (from `x-forwarded-for`), the lead record (`leadRecord()` in `attribution-server.ts`: the eleven posted
  names, then the new columns), `fbp`, `fbc` (from the `_fbp`/`_fbc` cookies). Never files, consent, the honeypot or
  sensitive fields (health, dates of birth).
- A 5 second timeout (`AbortSignal.timeout(5000)`); 200 and 202 count as delivered; any failure is logged with the
  status only and never blocks the visitor or the thank-you page.
- Off unless both variables are set: they are set only for the live (Production) environment on the host, never in
  `.env.local` or preview deployments. `.env.example` lists the two names only.
- The portal's own Next.js example (in its admin) is the reference.
- **Live:** the project in the portal admin (domain = the live domain), `LEADS_ENDPOINT` and `LEADS_WRITE_KEY` set
  for Production only, then the GET check, which stores nothing (the convert-to-wordpress kit's
  `scripts/report/leads-check.py` works for any site; the developer runs it with the key from the environment or its
  hidden prompt), then one TEST lead per form after the developer agrees; the portal gets the record.

## Both targets

The code is in from phase 3; the endpoint and key go in on live only (typed by the developer), and the GET check
passes before the switch. Live QA: each test lead reaches the portal too (its admin shows the count per form). The
phase 3 proof adds "a leads portal sender" (the code).
