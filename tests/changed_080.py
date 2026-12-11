"""0.8.0: text changed on purpose. The company's new attribution standard (convert-to-wordpress 0.16.0,
landing-page 0.4.0): nextjs.md points at the rules and the starter files instead of its prose copy of the eleven
fields; wordpress.md, phase-steps.md, qa.md and live.md carry the new proof (intent line, both sections, "Paid
Search (Google Ads)", "Direct"); SKILL.md > Every site says the same in fewer bytes. Older "nothing lost" tests
apply these (after 0.7.0's) before comparing."""
from changed_070 import CHANGED_LINES as CHANGED_LINES_070, apply_changes as apply_070_and_older, apply_refs_070

BLOCKS_080 = tuple([('The footer and both emails (the lead email and the auto-reply) carry the agency badge with its link, dynamic,\n'
  "hidden only on the client's recorded request; every lead email has the eleven labelled attribution fields. "
  'WordPress:\n'
  '`references/wordpress.md` (convert-to-wordpress 0.12.0 or later); Next.js: `references/nextjs.md`.\n',
  'The footer and both emails (lead email, auto-reply) carry the agency badge with its link, dynamic, hidden only '
  'on\n'
  "the client's recorded request; every lead email has the intent line and both attribution sections. WordPress:\n"
  '`references/wordpress.md` (convert-to-wordpress 0.16.0 or later); Next.js: `references/nextjs.md`.\n')])

# Reference blocks: file name -> ((old, new), ...), applied to the 0.7.0 text.
REF_BLOCKS_080 = {'live.md': [('  `references/forms-email.md` > The leads portal, 0.10.2 or later); without one, leads go by email '
              '(with the Lead\n'
              '  source table) and, on WordPress, CFDB7, and there is no portal step. With one: the code is in '
              'from phase 3, the\n',
              '  `references/forms-email.md` > The leads portal, 0.10.2 or later); without one, leads go by email '
              '(with their\n'
              '  attribution) and, on WordPress, CFDB7, and there is no portal step. With one: the code is in from '
              'phase 3, the\n'),
             ('  `?utm_source=qa&utm_medium=test&utm_campaign=launch&gclid=TEST&gad_campaignid=123` shows the '
              'eleven rows in the\n'
              "  email's Lead Attribution table (and in the portal, if any; WordPress: in CFDB7 and the app the "
              "profile's connector\n"
              "  plugin feeds); both emails and the footer show the agency badge, linked (WordPress: the kit's "
              '`live-qa.py` check\n'
              '  11); tracking and the conversion (`generate_lead`) fire; nothing from\n',
              '  `?utm_source=google&utm_medium=cpc&utm_campaign=Test&gclid=TEST` shows "Paid Search (Google '
              'Ads)", the intent\n'
              '  line and both sections (the record in the portal, if any; WordPress: in CFDB7 and the app the '
              "profile's connector\n"
              '  plugin feeds), a plain visit "Direct"; both emails and the footer show the agency badge, linked '
              '(WordPress: the\n'
              "  kit's `live-qa.py` check 11); the auto-reply's value blocks only when set; tracking and the "
              'conversion\n'
              '  (`generate_lead`) fire; nothing from\n')],
 'nextjs.md': [('- **Where the lead came from (form attribution): the company standard,** on every lead form by '
                'default, no\n'
                '  package: the eleven fields with the same labels, posted names, order and values as '
                'convert-to-wordpress 0.12.0\n'
                '  (its `references/forms-email.md` > Where the lead came from: the table, "none" for an empty '
                'value, the extra\n'
                '  rows, the source in words), read there. The labels, in this order: Lead Source, Google Ads '
                'Campaign ID, Google\n'
                '  Click ID, Landing Page, Referrer, Lead Source Date, Form Submitted From, First Touch Source, '
                'First Visit Date,\n'
                '  First Touch Landing Page, First Touch Referrer. In Next.js:\n'
                '  - **Browser, first party only** (`src/lib/attribution.ts`, a small client module loaded once in '
                'the root layout):\n'
                '    two visits. The **first visit** in localStorage `kitwp_attr_first`, kept 90 days; the '
                '**latest campaign visit**\n'
                '    (the last one that came with campaign tags, an ad click id or from another website) in '
                '`kitwp_attr_last`, kept\n'
                '    the same way. Each: the campaign tags (utm_source, utm_medium, utm_campaign, utm_term, '
                'utm_content, utm_id), the\n'
                '    ad click ids (gclid, gbraid, wbraid, fbclid, msclkid), `gad_campaignid`, its first page with '
                'its query (without\n'
                '    any parameter whose value holds an "@"), the site that sent it (host and path), its time '
                '("YYYY-MM-DD HH:MM"\n'
                '    UTC). Nothing leaves the browser until the visitor sends a form; nothing goes to a third '
                'party. Storage\n'
                "    blocked: the form still gets this page's values.\n"
                '  - **Consent as the kit\'s "auto":** Google Consent Mode in the dataLayer. A page that sets a '
                'consent default has\n'
                '    a banner: the visits go to localStorage only once `ad_storage` or `analytics_storage` is '
                'granted; until then,\n'
                '    and after an update with neither granted, only this visit is kept (sessionStorage), and a '
                'decline removes the\n'
                '    stored visits. No consent default on the page: no banner, stored as above. Either way the '
                'form gets this\n'
                "    visit's values.\n"
                '  - **Hidden fields on every lead form,** filled at load, on first focus and at submit. The '
                'latest campaign visit:\n'
                '    `utm_source`, `utm_medium`, `utm_campaign`, `utm_term`, `utm_content`, `utm_id`, `gclid`, '
                '`gbraid`, `wbraid`,\n'
                '    `fbclid`, `msclkid`, `gad_campaignid`, `landing_page`, `referrer`, `last_seen`. The first '
                'visit:\n'
                '    `first_source`, `first_medium`, `first_campaign`, `first_term`, `first_content`, `first_id`, '
                '`first_gclid`,\n'
                '    `first_gbraid`, `first_wbraid`, `first_fbclid`, `first_msclkid`, `first_gad_campaignid`, '
                '`first_landing_page`,\n'
                '    `first_referrer`, `first_seen`.\n'
                "  - **Checked on the server** (`src/lib/attribution-server.ts`, `import 'server-only'`, called by "
                "every form's\n"
                '    action): only those names, strings, cleaned, capped (1000 for the landing pages, 500 for the '
                'referrers, 16 for\n'
                '    the times, 200 for the rest), http(s) addresses only; anything else dropped. Then the server '
                'works out the\n'
                "    eleven (a posted standard name is always replaced); the two dates in the site's time zone "
                '(`timeZone` in\n'
                "    `src/content/site.ts`). Without JavaScript the form page's own address (the `Referer` header) "
                'gives its\n'
                '    campaign tags and click ids. Reporting only: never used to decide anything about a lead.\n'
                "  - **The lead email's Lead Attribution table,** under the lead details, in the HTML and the "
                'plain-text part\n'
                '    ("Label: value" lines), every value escaped: a title row "Lead Attribution", bold, on the '
                "design's brand colour\n"
                '    (from the tokens) with black (#1a1a1a) or white text, whichever has the higher contrast (no '
                'brand colour:\n'
                '    #28292D with white); the eleven rows in order, then the extra rows; label cells grey '
                '(#fafafa), a 38% label\n'
                '    column, 1px #dddddd borders, Arial 13px. "Form Submitted From" comes from the server\'s own '
                'record, so it shows\n'
                '    without JavaScript too.\n'
                '  - **No CRM or app connection for Next.js builds yet:** the eleven go to the lead email (and, '
                'under their posted\n'
                '    names, to the leads portal when the profile names one); the developer says when and how a '
                'connection comes.\n'
                "  - **The conversion:** at submit the form's client part stores the form's name, source, medium "
                'and the time in\n'
                '    sessionStorage `kitwp_lead`; `/thank-you` pushes one `generate_lead` to the dataLayer with '
                '`form_name`,\n'
                '    `lead_source` and `lead_medium` when that entry is under 30 minutes old, then removes it, so '
                'a refresh or a\n'
                '    direct visit pushes nothing.\n',
                '- **Where the lead came from (form attribution): the company standard,** on every lead form by '
                'default. Pointed\n'
                '  to, never copied here:\n'
                "  - **The rules:** convert-to-wordpress's `references/forms-email.md` > Where the lead came from "
                '(0.16.0 or later):\n'
                '    channel, platform, intent score, the journey, consent, the one `attribution` field and its '
                'server checks, the\n'
                '    lead record and `generate_lead`.\n'
                "  - **The code:** the landing-page skill's Next.js starter (`assets/nextjs-starter/`, 0.4.0 or "
                'later), copied as\n'
                '    it is: `src/lib/attribution.ts`, `attribution-fields.ts`, `attribution-server.ts` and '
                '`lead-email.ts` (with\n'
                '    `lead-schema.ts`, which it imports); `src/components/Attribution.tsx` (root layout) and '
                '`ThankYouEvent.tsx`\n'
                '    (the thank-you page); the `site.ts` exports they read (`site` with `agencyBadge`, '
                '`brandColour`, `timeZone`;\n'
                '    `leadForm` with `autoReply`; `attribution`), named as in the starter. Its '
                '`src/app/api/lead/route.node.ts`\n'
                '    shows the server side (`parseAttribution`, `cleanAttribution`, `leadEmail`, `autoReplyEmail`) '
                'and\n'
                '    `LeadForm.tsx` the form side (`data-lead-form`, `fillLeadForm`, `rememberLead`). Settings '
                'change in `site.ts`.\n'
                '  - **The lead email:** first line "HOT LEAD · Intent 45/100", the form\'s rows, then "Where this '
                'lead came from"\n'
                '    and "What they did", each row only when it has a value.\n'
                '  - **The auto-reply:** the value blocks in `site.ts` `leadForm.autoReply` (rating text and '
                'reviews link, up to 4\n'
                '    services, up to 2 next steps), each left out while empty. Both emails end with the agency '
                'badge, linked.\n'
                '  - **No CRM or app connection for Next.js builds yet:** the lead record goes to the lead email '
                '(and to the leads\n'
                '    portal when the profile names one); the developer says when and how a connection comes.\n'
                "  - **Upgrading** a Next.js site on the 11-field block: the landing-page skill's "
                '`references/nextjs.md` >\n'
                '    Upgrading a landing site on the 11-field block.\n'),
               ('    `ip_address` (from `x-forwarded-for`), the cleaned attribution fields under the same names '
                '(`gclid` from the\n'
                '    visit), `fbp`, `fbc` (from the `_fbp`/`_fbc` cookies). Never files, consent, the honeypot or '
                'sensitive fields\n'
                '    (health, dates of birth).\n',
                '    `ip_address` (from `x-forwarded-for`), the lead record (`leadRecord()` in '
                '`attribution-server.ts`: the eleven\n'
                '    posted names, then the new columns), `fbp`, `fbc` (from the `_fbp`/`_fbc` cookies). Never '
                'files, consent, the\n'
                '    honeypot or sensitive fields (health, dates of birth).\n'),
               ('opened with `?utm_source=qa&utm_medium=test&utm_campaign=launch&gclid=TEST&gad_campaignid=123`: '
                "the email's Lead\n"
                'Attribution table (and the portal, if any) shows the eleven rows with those values; a lead from a '
                'plain visit shows\n'
                'Lead Source "Direct" and "none" rows; both emails end with the agency badge, linked).\n',
                'opened with `?utm_source=google&utm_medium=cpc&utm_campaign=Test&gclid=TEST` shows "Paid Search '
                '(Google Ads)", the\n'
                'intent line and both sections (the portal, if any, gets the record); a plain visit shows '
                '"Direct"; both emails end with\n'
                'the linked badge; the auto-reply shows its value blocks only when set).\n')],
 'phase-steps.md': [('  page opened with `?gad_campaignid=123&gclid=TEST&utm_source=google` shows the eleven Lead '
                     'Attribution rows in\n'
                     '  order with values, a plain post Lead Source "Direct" and "none" rows, and the lead email '
                     'and the auto-reply each\n'
                     '  end with the linked agency badge (mail capture); `/thank-you` pushes one `generate_lead` '
                     "(the browser's\n",
                     '  page opened with `?utm_source=google&utm_medium=cpc&utm_campaign=Test&gclid=TEST` shows '
                     '"Paid Search (Google\n'
                     '  Ads)", the intent line and both sections, a plain post "Direct", both emails end with the '
                     'linked agency badge, the\n'
                     "  auto-reply's value blocks only when set (mail capture); `/thank-you` pushes one "
                     "`generate_lead` (the browser's\n"),
                    ('  the eleven rows, and the agency badge in both emails), the footer badge and its link (curl '
                     'and grep),\n',
                     '  "Paid Search (Google Ads)", the intent line and both sections, the badge in both emails), '
                     'the footer badge and\n'
                     '  its link (curl and grep),\n')],
 'qa.md': [('  `?gad_campaignid=123&gclid=TEST&utm_source=google` shows the eleven Lead Attribution rows in order '
            'with values\n'
            '  (Lead Source "Google Ads", Campaign ID 123, Click ID TEST) in the email, CFDB7 (WordPress) and the '
            'portal payload\n'
            '  (when there is a portal), a plain post shows Lead Source "Direct" and "none" rows, a tampered or '
            'oversized value\n'
            '  is cut or dropped, and `/thank-you` pushes one `generate_lead`.\n',
            '  `?utm_source=google&utm_medium=cpc&utm_campaign=Test&gclid=TEST` shows "Paid Search (Google Ads)", '
            'the intent\n'
            '  line and both sections in the email (the record in CFDB7 on WordPress and the portal payload when '
            'there is a\n'
            '  portal), a plain post shows "Direct", the auto-reply shows its value blocks only when set, a '
            'tampered or\n'
            '  oversized value is cut or dropped, and `/thank-you` pushes one `generate_lead`.\n')],
 'wordpress.md': [("came from, 0.12.0 or later): built into the kit's theme on every Contact Form 7 form, nothing "
                   'to set up: the first\n'
                   'visit and the latest campaign visit in hidden fields, and the eleven labelled fields in order '
                   "in the lead email's\n"
                   "Lead Attribution table (its title row in `KITWP_BRAND_COLOUR`, set from the design's brand "
                   'colour) and the CFDB7\n'
                   "columns; on live every lead form is mapped in the app the profile's connector plugin feeds "
                   '(its > The CRM or app).\n'
                   "The hidden fields don't change the Figma look. Its consent setting\n",
                   "came from, 0.16.0 or later): built into the kit's theme on every Contact Form 7 form, nothing "
                   'to set up. 0.16.0\n'
                   'changed it: the lead email opens with the intent line, then "Where this lead came from" and '
                   '"What they did" (the\n'
                   "journey; titles in `KITWP_BRAND_COLOUR`, from the design's brand colour), and the auto-reply "
                   'gets value blocks\n'
                   '(Theme Settings > Auto-reply fields). On live every lead form is mapped in the app the '
                   "profile's connector plugin\n"
                   'feeds (its > The CRM or app). A site on the 11-field block: its > Upgrading a site on the '
                   '11-field block. The one\n'
                   "hidden field doesn't change the Figma look. Its consent setting\n")]}


def apply_080(text):
    """An older SKILL.md (or one of its sections), already as 0.7.0 words it, as 0.8.0 words it."""
    for a, b in BLOCKS_080:
        text = text.replace(a, b)
    return text


def apply_changes(text):
    """An older SKILL.md (or its Rules section) as the current release words it."""
    return apply_080(apply_070_and_older(text))


def apply_refs_080(name, text):
    """An older reference file (0.5.0 or later) as 0.8.0 words it."""
    text = apply_refs_070(name, text)
    for a, b in REF_BLOCKS_080.get(name, ()):
        text = text.replace(a, b)
    return text


def _gone(pairs):
    return {line.strip() for a, b in pairs for line in a.splitlines()
            if line.strip() and line.strip() not in {x.strip() for x in b.splitlines()}}


LINES_080 = _gone(BLOCKS_080) | _gone(p for v in REF_BLOCKS_080.values() for p in v)
CHANGED_LINES = CHANGED_LINES_070 | LINES_080
