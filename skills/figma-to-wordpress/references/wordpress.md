# The WordPress target

WordPress is built with the **convert-to-wordpress** skill's kit and rules: setup, theme, fields, forms, emails, SEO,
security, launch and live QA. This file does not repeat them. It says where to find them and what differs when the
source is a Figma design instead of an existing website.

## Find the kit

- Installed skill: `~/.claude/skills/convert-to-wordpress/` (a clone of github.com/KuyaLoy/convert-wordpress-skill;
  it has `SKILL.md`, `scripts/`, `assets/`, `references/` and the developer's `profile.local.json`). In another
  tool, that tool's skills folder (the kit's `references/agents.md` > Where the skill lives, and updating it).
- Read its **WordPress essentials**, `references/wordpress-essentials.md` (from its 0.8.0; an older kit: its
  SKILL.md), only the part for the current phase, and use the scripts each item names by path. Not installed: ask
  the developer once where it is, or clone it with their OK.
- Its rules for WordPress itself apply unchanged: plugins, theme and prefix, ACF field model and Theme Settings,
  seeding, Contact Form 7 and the branded emails, spam protection, Yoast, hardening, the client's wp-admin, launch
  and rollback, live QA and the report format.

## Phase 1: setup in one go

Run the kit's setup (its `references/phase-steps.md` > P1 Setup, 0.10.0 or later) without stopping at each step (one OK
for the whole list of downloads and installs, each named with its source and size, unless the developer's profile says
otherwise):

1. The local site: folder, address and database as the kit's doctor suggests (or the task says).
2. WordPress downloaded and checked, `wp-config.php` written by the kit's scripts (local environment, debug log):
   `scripts/setup/get-wordpress.py` and `make-wp-config.py`.
3. Installed by `scripts/setup/install-wp.py <wp_root> --url <local url> --profile <kit>/profile.local.json` with
   the developer's default local admin from that profile (its `local_admin` entry). Read at run time, used only on
   this local site, never written to any file of the build. No default in the profile: the developer types it.
4. Plugins: ACF PRO from the developer's zip (`plugin_zips.acf_pro`), activated by the profile's
   `acf_pro_license`, which the kit's `make-wp-config.py` writes only into local wp-config files (its
   `references/setup.md` > Starter plugins); Contact Form 7, Yoast SEO, Duplicator Pro from the profile's
   `plugin_zips.duplicator_pro` when set (0.9.12 or later), and the profile's `required` extra plugins with
   `"where": "all"` (or no `where`), never its `"where": "live"` ones; Redirection only if the site
   needs redirects. The list per environment is the kit's, never copied here: its
   `references/wordpress-essentials.md` > Plugins (0.9.11 or later). Nothing from the live list locally or on
   staging (Live, below).
5. The theme, by the starter rule (the plan states the choice and one reason; the developer can override; the
   task's word wins). A Figma design is never a Tailwind source, so:
   - **clearly easier in Tailwind** (a design system with repeating tokens: Figma variables or styles, many
     reusable sections and components): the kit's Tailwind starter, **_tw**;
   - **a normal site that doesn't really need Tailwind** (small, mostly one-off layouts, plain CSS expected):
     **Barebones** with CSS-variable tokens.
   Prepared by the kit (its setup names both). Activate it, build its assets, PHPCS clean (SKILL.md rule 13).
6. Tokens: `_figma/tokens.json` becomes the theme's tokens: on _tw the Tailwind `@theme` block, on Barebones CSS
   variables in one tokens file (colours, fonts, type scale, radii, shadows, spacing, container). Fonts
   self-hosted in the theme (`font-display: swap`, only the weights used, the LCP font preloaded).
7. Permalinks `/%postname%/`, the site's language and timezone, "Discourage search engines" on (local only).
8. `_figma/.htaccess` with `Require all denied`; check it answers 403.

Phase 1's QA: the site loads, admin works, plugins active, no notices in debug.log, tokens render (a quick test
page with the type scale and colours, deleted after), `_figma/` answers 403.

## Phase 2: sections become fields

- Every page is a WordPress page (URLs at the root). Pages that share a layout get a fixed template; one-off pages
  use one Flexible Content field ("Page Sections") whose layouts are the sections.
- Build each section as a template part with `data-section="<slug>"` on its root (the check script finds it there).
  Markup from the spec; fields from the start; seeded with the Figma copy verbatim, so the page shows the design
  right after seeding. Anything used on two pages (phone, address, CTA, footer, social links) lives in Theme
  Settings: one group with tabs across the top (the kit's field builder default, placement "top"; "left" only when
  the developer asks): the kit's `references/build.md` > ACF: JSON, the builder, sync, Theme Settings (0.9.12 or later).
- Global values (phone, email, prices, hours): the kit's, as they are (Theme Settings > Global values). Content and
  Yoast text write `{phone}`, never the typed value; the theme's `AGENTS.md` lists the names.
- Field names editors understand (labels in plain words, instructions where needed, defaults from Figma).
- A mega menu (site.json `"mega_menu": true`): its own options page, every part a field: the kit's
  `references/build.md` > Mega menu. Images: the best original (Figma's 2x PNG or JPG export, never a compressed
  WebP), no upscaling, the sharpness list: the kit's `references/build.md` > Media. The login page in the site's
  design: the kit's `references/build.md` > The login page.
- Location or suburb pages (one per suburb, hundreds or more): the kit's feature, never a Page per suburb: the
  kit's `references/build.md` > Location pages.
- Images go into the Media Library and into their fields (never hard-coded); the theme prints them with
  `wp_get_attachment_image()` and correct `sizes`, the LCP image with `fetchpriority="high"` and no lazy loading.
- Global parts: header, footer, menus (WordPress menus), mobile menu (a gap in most files: built from the design
  system), pop-ups and banners as in Figma.
- The agency badge in the footer's bottom bar on every site, even when Figma has none: the kit's rule as it is (its
  `references/build.md` > Foundation: CSS, head, clean-up, global layout, its Agency badge, 0.12.0 or later: dynamic from Theme Settings > Branding with its link,
  hidden only with the client's recorded request). Never copied here. Where Figma lacks it, it is a known diff in
  the footer's pixel check (pixel-perfect builds) (`references/qa.md` section 3): noted in the footer's spec, judged by its element lines.
- Thank-you and 404 always exist, from the design's parts when Figma lacks them.

## Phase 3: forms and email

The kit's forms and email rules apply as they are (Contact Form 7 holding each form and its email, the theme printing
the form as the design shows it, branded HTML emails for the notification and the auto-reply, spam protection,
thank-you redirect). The form's look comes from the Figma spec: fields, labels, errors and success states (states
Figma lacks are built from the design system and listed).

Leads go by email and CFDB7. Leads portal: only if the settings name a Leads portal: `references/leads-portal.md`.

Where leads are stored: the kit's rule 17 (Leads: CFDB7 only) and its `references/forms-email.md` > Where leads are
stored: CFDB7 only (0.10.1 or later), as they are. Its pre-QA self-check reports any storage of the build's own as a
`lead-storage` finding (file:line). Never copied here.

Form attribution: the company standard, the kit's rule as it is (its `references/forms-email.md` > Where the lead came
from, 0.16.0 or later): built into the kit's theme on every Contact Form 7 form, nothing to set up. The lead email meets
its lead-email standard (`references/qa-reader.md` > 8. Checklists; titles in `KITWP_BRAND_COLOUR`, from the design's
brand colour); the auto-reply's value blocks: Theme Settings > Auto-reply fields. On live every lead form is mapped in
the app the profile's connector plugin feeds (its > The CRM or app). A site on the 11-field block: its > Upgrading a
site on the 11-field block. The one hidden field doesn't change the Figma look. Its consent setting
(`KITWP_ATTRIBUTION_CONSENT`) follows the site's consent banner, decided at the plan. A WordPress site the kit did not
build gets the same as a must-use plugin (the kit's `scripts/launch/lead-source-plugin.py`). The plan's Recommended
additions: one line, as in the kit's `assets/plan/PLAN.template.md`.

Form layout: the kit's `references/forms-email.md` > Form layout (0.12.0 or later): a form Figma has is built 1:1
from the spec; a lead form where Figma has none uses the kit default (`form_class` `kitwp-form`), proven with its
`form-layout.mjs`. Both emails: its > The auto-reply and the agency badge (0.12.0 or later): every form's lead email
and auto-reply in the branded HTML template, each ending with the agency badge, linked; its self-check (class
`branding`) and `live-qa.py` (check 11) fail without them. Never copied here.

## QA: prevent, then converge

- **Prevent:** the kit's pre-QA self-check (`scripts/report/self-check.py <wp_root> --url <local url> --profile
  <kit>/profile.local.json`) before every QA run: its `references/phases-and-qa.md` > The self-check before every QA
  run (0.9.11 or later; `--profile` flags GTM or ACF tracking fields in the theme when the profile names a tracking
  plugin).
- **Converge:** one full run per site, then fix passes re-checking what changed, pixel only on the routes the kit's
  `changed-routes.py` names: its `references/phases-and-qa.md` > The fix loop (`references/qa.md` section 10 here).

## Phase 4: SEO, security, speed

The kit's SEO and security rules apply (Yoast seeded, schema, canonicals, noindex thank-you, redirects for old URLs
if the site replaces one, hardening, private files 403). Every redirect on live is in the Redirection plugin, never
in `.htaccess` (host rules only) or theme code. Tracking as the kit's `references/seo-security.md` > Tracking: when
the profile names a tracking plugin (`tracking.plugin`), it is the only way, with no ACF tracking fields or options
page and no GTM in the theme; the plugin goes on live only and is filled from the tracking task. Speed: built in
from the first section (rule 6 of SKILL.md). The cache plugin is the live checklist's (LiteSpeed Cache unless the
profile's `cache_plugin` names another), on every live site (set by the go-live finish, Live below) and never
locally or on staging. A heavy design (background video, large imagery, many animations) uses more of its options
only on request, one at a time, each followed by a parity check, never a second speed plugin (the kit's
`references/seo-security.md` > Performance).
Comments: the kit's `references/build.md` > Comments off, as it is: off unless the brief says the blog needs them,
decided at the plan (site.json `"comments"`).

## Live

The kit's launch steps (its `references/phase-steps.md` > P6 Launch, 0.10.0 or later), one at a time, with the developer
doing every step that needs a password or a payment. The package: the kit's `duplicator-filters.py` or `package.py`
(0.9.13 or later), which leave out its private and agent files (`_plan`, `_setup`, `tasks`, `eod`, `.agents`,
`AGENTS.md`, `handoff*`) and this build's `_figma/`. Report the package check with its output (the archive's top level
it prints; `package.py --check-zip <archive> <theme>` for a backup built in wp-admin), and `_figma` must not be in it.
Staging after a Duplicator import: the kit's must-use environment file and `acf-json/.htaccess` travel in the package;
check the environment says staging and `live-qa.py --hidden` passes (its `references/launch.md`).
After the move: **the live plugin checklist**, the one list, in the kit's `assets/launch/RUNBOOK.template.md`
section 4 (and `references/launch.md` > After the installer, 0.9.11 or later); never copied here. In short: the
profile's live plugins from the developer's plugin folder (`"where": "live"` ones installed here first; each zip's
version checked before go-live), Contact Form CFDB7, Converter for Media, Redirection when the site has any
redirect, the reCAPTCHA v3 keys on every form and the cache plugin (LiteSpeed Cache unless the profile names another).
Live has exactly the kit's list and nothing else unless the task asks (site.json `"task_plugins"`). Staging gets
ACF PRO, Contact Form 7 and Yoast SEO (Redirection if needed), none of the live list, and stays noindex. Then search
engines allowed, debug off, live QA, where the kit's `scripts/report/plugin-check.py <wp_root>/_plan/site.json --env
live --profile <kit>/profile.local.json --list <wp plugin list JSON>` says OK (staging: `--env staging`).
**The go-live finish** is the kit's `references/launch.md` > Go-live finish, never copied here: updates first,
Converter for Media run, LiteSpeed Cache on its Essentials preset, comments off, the hidden login (WPS Hide Login,
live only), Duplicator deleted before the report once live QA is at 0 (no extra ask), Wordfence the very last step
(application passwords left on for Nova; nova-ready and live-qa again, then `plugin-check.py ... --env live --done
--files <listing>`, the kit's RUNBOOK section 5).
**Edits on live after launch** follow the kit's `references/launch.md` > Changes on live after launch: exact-copy
backups, never through File Manager's editor; no Preview Changes on a big-ACF live page before PHP
`max_input_vars` covers its inputs (in a task tab also zoho-command-center's `references/safety.md` > Live WordPress
edits).
