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
- **Agency badge, on every site** (the same rule as convert-to-wordpress's `references/build.md` > Foundation: CSS, head, clean-up, global layout, its Agency badge,
  0.12.0 or later), even when Figma has none: in the footer's bottom bar next to the copyright; a footer without
  one gets one in the footer's own style. Dynamic, never hard-coded in the component: `agencyBadge` (image, link,
  alt) in `src/content/site.ts`, filled from the developer's profile `branding`; its `hide` works only with the
  task's note that the client asked. It stands alone in the footer and emails: no "Website by", "Site by", "Powered by"
  or "Built by" text beside it; a design that has such text loses it, named in the plan. SVG is fine on the web. Where Figma lacks it, a known diff in the footer's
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

The landing-page skill's Next.js starter (`skills/landing-page/assets/nextjs-starter/` in its repo; installed:
`~/.claude/skills/landing-page/assets/nextjs-starter/`) already ships the tested lead pipeline: copy its files as they
are (only `site.ts` values change; any other change listed with its reason in the notes), never rebuild them:
- **The handler:** `src/app/api/lead/route.node.ts` (validation, honeypot, reCAPTCHA v3, the per-IP limit, both
  emails; a post without JavaScript gets a 303 to the thank-you page), with `src/lib/lead-schema.ts` (zod),
  `mail.ts` (nodemailer over SMTP; `.mail-dry-run/` locally), `recaptcha.ts`, `recaptcha-client.ts`,
  `rate-limit.ts`, `lead-endpoint.ts` and `lead-email.ts`; the env names in its `.env.example` (names only; the keys
  are set by the developer, `.env.local` never committed). Another mail service the task names replaces `mail.ts`
  only.
- **The form:** `src/components/LeadForm.tsx` restyled to the Figma spec, its field names, honeypot, error elements
  and `data-lead-form` kept; `src/app/thankyou/page.tsx` (noindex, one `generate_lead`) and
  `src/app/form-error/page.tsx`.
- **The thank-you path** is the starter's `thankYouPath` in `src/content/site.ts`: `/thankyou/`.
- **The lead test:** its `scripts/lead-test.mjs` (`npm run test:lead`), then the landing-page skill's
  `scripts/form-check.mjs --base <local url>` in a browser; their result lines are the phase 3 proof.
- Leads go only to the email, never to a database, file or admin page of the build's own. Leads portal: only if the
  settings name a Leads portal: `references/leads-portal.md`.
- **Where the lead came from (form attribution): the company standard,** on every lead form by default. Pointed
  to, never copied here:
  - **The rules:** convert-to-wordpress's `references/forms-email.md` > Where the lead came from (0.16.0 or later):
    channel, platform, intent score, the journey, consent, the one `attribution` field and its server checks, the
    lead record and `generate_lead`.
  - **The code:** the same starter, copied as it is: `src/lib/attribution.ts`, `attribution-fields.ts`,
    `attribution-server.ts` with the handler files above; `src/components/Attribution.tsx` (root layout) and
    `ThankYouEvent.tsx` (the thank-you page); the `site.ts` exports they read (`site` with `agencyBadge`,
    `brandColour`, `timeZone`; `leadForm` with `autoReply`; `attribution`), named as in the starter. Settings change
    in `site.ts`.
  - **The lead email:** every lead form's lines of convert-to-wordpress's `references/forms-email.md` > The
    lead-email standard: pass/fail lines go in checks.md; proof: the starter's `lead-test.mjs` here, and
    convert-to-wordpress's `scripts/report/lead_email_check.py <saved email> --expect paid|direct` on each saved live
    test lead (> Live).
  - **The auto-reply:** the value blocks in `site.ts` `leadForm.autoReply` (rating text and reviews link, up to 4
    services, up to 2 next steps), each left out while empty. Both emails end with the agency badge, linked.
  - **No CRM or app connection for Next.js builds yet:** the lead record goes to the lead email; the developer says
    when and how a connection comes.
  - **Upgrading** a Next.js site on the 11-field block: the landing-page skill's `references/nextjs.md` >
    Upgrading a landing site on the 11-field block.

## Phase 4: SEO, security, speed

- Metadata API: `metadata` or `generateMetadata` per route (title, description, canonical, Open Graph, Twitter);
  `app/sitemap.ts`, `app/robots.ts`; JSON-LD in a `<script type="application/ld+json">` per page where it fits
  (Organization or LocalBusiness, BreadcrumbList, FAQPage only with answers).
- `/thankyou/` (the starter's `thankYouPath`) noindex and out of the sitemap; a real `not-found.tsx` with the
  design's parts.
- Security headers in `next.config.ts` (`X-Content-Type-Options`, `Referrer-Policy`, `X-Frame-Options` or CSP
  `frame-ancestors`, `Permissions-Policy`); no secrets in client code (`NEXT_PUBLIC_` only for public values).
- Speed: `next build` with no warnings (`npm run build > _figma/logs/build.log 2>&1`; the chat gets the result
  line and any warning, `references/qa.md` section 11); check the bundle for anything heavy; `next/script` with
  `lazyOnload` or `afterInteractive` for third-party scripts (GTM per the task); PageSpeed Insights on the deployed
  preview.

## Live

Deploy where the task says (Vercel by default: the developer connects the repo and sets the environment variables).
Domain and redirects as the task says. One TEST lead per form after the developer agrees (one from a page opened with
`?utm_source=google&utm_medium=cpc&utm_campaign=Test&gclid=TEST`, one from a plain visit), each saved and checked with
convert-to-wordpress's `lead_email_check.py --expect paid|direct` against the lead-email standard's lines in checks.md;
the auto-reply shows its value blocks only when set; the landing-page skill's `scripts/live_check.py <live url>
--endpoint /api/lead/ --thankyou /thankyou/` for headers, private paths, robots, sitemap and the thank-you noindex.
Leads portal: only if the settings name a Leads portal: `references/leads-portal.md`.
Live QA as in SKILL.md.
