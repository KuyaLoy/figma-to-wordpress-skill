# The Next.js target

Used when the task asks for Next.js (or the developer chooses it at intake). Same phases, QA and progress page as
WordPress; only the stack differs.

## Phase 1: setup

- `npx create-next-app@latest <name> --ts --tailwind --eslint --app --src-dir --import-alias "@/*"` (ask before the
  install; it downloads packages). Node LTS. Commit the fresh app before any change.
- Tokens: `_figma/tokens.json` becomes Tailwind's theme. Tailwind 4: an `@theme` block in `src/app/globals.css`
  (`--color-brand: #f5412c; --font-sans: var(--font-inter); --text-h1: 3.5rem; --text-h1--line-height: 4rem; ...`).
  Tailwind 3: `tailwind.config.ts` `theme.extend`. Utilities on tokens; custom CSS only where utilities can't. A
  value with no token gets one; no arbitrary values (`text-[19px]`, `bg-[#...]`) and no hex outside the theme.
- Fonts: `next/font/google` (or `next/font/local` for licensed files) with `display: 'swap'`, exposed as CSS
  variables and mapped in the theme. Only the weights Figma uses.
- Container: the designed desktop width (often 1440) as the max width, centred; sections that bleed to the edge in
  Figma keep their full-width background.
- Lint, format and type check clean at every phase gate: `npm run lint` (ESLint), `npx prettier --check .`
  (Prettier added as a dev dependency with `prettier-plugin-tailwindcss`), `npx tsc --noEmit`. Remove the
  starter's demo files and assets the site doesn't use (SKILL.md rule 13).

## Phase 2: pages

- App Router: one folder per route under `src/app/`, the URLs from the task or the menu in Figma. Global parts in
  `src/components/site/` (header, footer, mobile menu), sections in `src/components/sections/`.
- **Agency badge, on every site** (the same rule as convert-to-wordpress's `references/build.md` > Agency badge,
  0.12.0 or later), even when Figma has none: in the footer's bottom bar next to the copyright; a footer without
  one gets one in the footer's own style. Dynamic, never hard-coded in the component: `agencyBadge` (image, link,
  alt) in `src/content/site.ts`, filled from the developer's profile `branding`; its `hide` works only with the
  task's note that the client asked. SVG is fine on the web. Where Figma lacks it, a known diff in the footer's
  pixel check (pixel-perfect builds) (`references/qa.md` section 3).
- Server Components by default; `'use client'` only for the interactive part (menu toggle, slider, accordion), kept
  as small as possible.
- Content: one typed file per page in `src/content/` (the Figma copy verbatim), unless the task names a CMS; then
  the CMS's schema follows the same sections.
- Global values (phone, email, prices, hours): the landing-page starter's, copied as they are: `values` in
  `src/content/site.ts` and `applyTokens()` (`src/lib/tokens.ts`). Content and metadata write `{phone}`, never the
  typed value.
- Images: `next/image` with the real `width` and `height`, `sizes` matching the layout at each breakpoint,
  `priority` (and `fetchPriority="high"`) only on the LCP image, everything else lazy. Assets in `public/images/`.
- SVG icons as components or files, keeping their width and height.
- Carousels: Swiper (`swiper/react`), imported only in the client component that uses it.
- Video: `<video muted playsInline preload="metadata" poster=...>`; autoplay only where Figma shows it playing.

## Phase 3: forms and email

- A Server Action (or `app/api/<form>/route.ts`) with schema validation (zod), a honeypot field, and the spam
  protection the task names (reCAPTCHA v3 or Cloudflare Turnstile). The keys go in environment variables the
  developer sets; `.env.local` is never committed, `.env.example` lists the names only.
- Mail through the task's service (Resend, SMTP, the client's provider). HTML email built from the design's colours
  and logo; a plain-text part too. The lead email and the visitor's auto-reply share one branded template (logo
  header, brand-colour footer strip) and both end with the agency badge, linked, from the same `agencyBadge` as the
  footer (a PNG at 2x: email clients show no SVG or WebP).
  Redirect to `/thank-you` (noindex) where the conversion fires.
- Without JavaScript the form still posts (progressive enhancement with a Server Action).
- Leads go only to the email and, when the profile names one, the leads portal (below), never to a database, file
  or admin page of the build's own.
- **Where the lead came from (form attribution): the company standard,** on every lead form by default. Pointed
  to, never copied here:
  - **The rules:** convert-to-wordpress's `references/forms-email.md` > Where the lead came from (0.16.0 or later):
    channel, platform, intent score, the journey, consent, the one `attribution` field and its server checks, the
    lead record and `generate_lead`.
  - **The code:** the landing-page skill's Next.js starter (`assets/nextjs-starter/`, 0.4.0 or later), copied as
    it is: `src/lib/attribution.ts`, `attribution-fields.ts`, `attribution-server.ts` and `lead-email.ts` (with
    `lead-schema.ts`, which it imports); `src/components/Attribution.tsx` (root layout) and `ThankYouEvent.tsx`
    (the thank-you page); the `site.ts` exports they read (`site` with `agencyBadge`, `brandColour`, `timeZone`;
    `leadForm` with `autoReply`; `attribution`), named as in the starter. Its `src/app/api/lead/route.node.ts`
    shows the server side (`parseAttribution`, `cleanAttribution`, `leadEmail`, `autoReplyEmail`) and
    `LeadForm.tsx` the form side (`data-lead-form`, `fillLeadForm`, `rememberLead`). Settings change in `site.ts`.
  - **The lead email:** first line "HOT LEAD · Intent 45/100", the form's rows, then "Where this lead came from"
    and "What they did", each row only when it has a value.
  - **The auto-reply:** the value blocks in `site.ts` `leadForm.autoReply` (rating text and reviews link, up to 4
    services, up to 2 next steps), each left out while empty. Both emails end with the agency badge, linked.
  - **No CRM or app connection for Next.js builds yet:** the lead record goes to the lead email (and to the leads
    portal when the profile names one); the developer says when and how a connection comes.
  - **Upgrading** a Next.js site on the 11-field block: the landing-page skill's `references/nextjs.md` >
    Upgrading a landing site on the 11-field block.
- **The leads portal** (only when the profile names one, as convert-to-wordpress's `references/forms-email.md` > The
  leads portal, 0.10.2 or later; without one, leads go by email only and none of this is built): a server-only
  `sendLead()` in `src/lib/leads.ts` (`import 'server-only'`), called from each form's action **whether the mail service
  succeeded or failed**, once per submission:
  - `POST` JSON to `process.env.LEADS_ENDPOINT` with `Authorization: Bearer ${process.env.LEADS_WRITE_KEY}`:
    `form` (the form's name), a unique `idempotency_key` (`crypto.randomUUID()`), the posted fields, `source_url`,
    `ip_address` (from `x-forwarded-for`), the lead record (`leadRecord()` in `attribution-server.ts`: the eleven
    posted names, then the new columns), `fbp`, `fbc` (from the `_fbp`/`_fbc` cookies). Never files, consent, the
    honeypot or sensitive fields (health, dates of birth).
  - A 5 second timeout (`AbortSignal.timeout(5000)`); 200 and 202 count as delivered; any failure is logged with the
    status only and never blocks the visitor or the thank-you page.
  - Off unless both variables are set: they are set only for the live (Production) environment on the host, never
    in `.env.local` or preview deployments. `.env.example` lists the two names only. They stay environment
    variables here (WordPress keeps them in ACF Theme Settings; Next.js has no ACF).
  - The portal's own Next.js example (in its admin) is the reference; the portal's address comes from the
    developer's profile or the task, never from this skill.

## Phase 4: SEO, security, speed

- Metadata API: `metadata` or `generateMetadata` per route (title, description, canonical, Open Graph, Twitter);
  `app/sitemap.ts`, `app/robots.ts`; JSON-LD in a `<script type="application/ld+json">` per page where it fits
  (Organization or LocalBusiness, BreadcrumbList, FAQPage only with answers).
- `/thank-you` noindex and out of the sitemap; a real `not-found.tsx` with the design's parts.
- Security headers in `next.config.ts` (`X-Content-Type-Options`, `Referrer-Policy`, `X-Frame-Options` or CSP
  `frame-ancestors`, `Permissions-Policy`); no secrets in client code (`NEXT_PUBLIC_` only for public values).
- Speed: `next build` with no warnings (`npm run build > _figma/logs/build.log 2>&1`; the chat gets the result
  line and any warning, `references/qa.md` section 11); check the bundle for anything heavy; `next/script` with
  `lazyOnload` or `afterInteractive` for third-party scripts (GTM per the task); PageSpeed Insights on the deployed
  preview.

## Live

Deploy where the task says (Vercel by default: the developer connects the repo and sets the environment variables).
Domain and redirects as the task says. The leads portal, when the profile names one: the project in the portal
admin (domain = the live domain),
`LEADS_ENDPOINT` and `LEADS_WRITE_KEY` set for Production only, then the GET check, which stores nothing (the
convert-to-wordpress kit's `scripts/report/leads-check.py` works for any site; the developer runs it with the key
from the environment or its hidden prompt), then one TEST lead per form after the developer agrees (one from a page
opened with `?utm_source=google&utm_medium=cpc&utm_campaign=Test&gclid=TEST` shows "Paid Search (Google Ads)", the
intent line and both sections (the portal, if any, gets the record); a plain visit shows "Direct"; both emails end with
the linked badge; the auto-reply shows its value blocks only when set).
Live QA as in SKILL.md.
