"""0.8.0: the company's new attribution standard (convert-to-wordpress 0.16.0, landing-page 0.4.0). nextjs.md points
at the rules and the starter's files instead of a prose copy that drifts; wordpress.md says what 0.16.0 changed and
points at the kit's upgrade section; every proof line uses the new test lead (intent line, both sections, "Paid
Search (Google Ads)", "Direct", the badge, the auto-reply's value blocks only when set). SKILL.md does not grow."""
import json
import os
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL_DIR = os.path.join(REPO, 'skills', 'figma-to-wordpress')
SIZE_070 = 18205  # bytes of the 0.7.0 SKILL.md
PROOF_URL = '?utm_source=google&utm_medium=cpc&utm_campaign=Test&gclid=TEST'
OLD = ('eleven labelled', 'eleven Lead Attribution rows', "Lead Attribution table", 'kitwp_attr_first',
       'kitwp_attr_last', '`first_gad_campaignid`', 'gad_campaignid=123', 'The labels, in this order',
       'Lead source table')


def read(*p):
    with open(os.path.join(*p), encoding='utf-8') as fh:
        return fh.read()


def ref(name):
    return flat(read(SKILL_DIR, 'references', name))


def flat(text):
    return ' '.join(text.split())


class Attribution080(unittest.TestCase):
    skill = read(SKILL_DIR, 'SKILL.md')
    nx = ref('nextjs.md')
    wp = ref('wordpress.md')

    def test_nextjs_points_not_copies(self):
        for s in ("convert-to-wordpress's `references/forms-email.md` > Where the lead came from (0.16.0 or later)",
                  "the landing-page skill's Next.js starter (`assets/nextjs-starter/`, 0.4.0 or later), copied as it is",
                  '`src/lib/attribution.ts`, `attribution-fields.ts`, `attribution-server.ts` and `lead-email.ts`',
                  '`src/components/Attribution.tsx` (root layout) and `ThankYouEvent.tsx`',
                  '`src/app/api/lead/route.node.ts`', '`leadForm` with `autoReply`; `attribution`',
                  'the one `attribution` field', '"HOT LEAD · Intent 45/100"',
                  '"Where this lead came from" and "What they did"', 'each left out while empty',
                  'Both emails end with the agency badge, linked',
                  "the landing-page skill's `references/nextjs.md` > Upgrading a landing site on the 11-field block",
                  '`leadRecord()` in `attribution-server.ts`'):
            self.assertIn(s, self.nx)

    def test_wordpress_points_to_the_kit(self):
        for s in ('`references/forms-email.md` > Where the lead came from, 0.16.0 or later',
                  'the lead email opens with the intent line', '"Where this lead came from" and "What they did"',
                  'Theme Settings > Auto-reply', 'its > Upgrading a site on the 11-field block',
                  '`KITWP_ATTRIBUTION_CONSENT`', '`scripts/launch/lead-source-plugin.py`'):
            self.assertIn(s, self.wp)

    def test_proof_lines(self):
        for name in ('phase-steps.md', 'qa.md', 'live.md', 'nextjs.md'):
            text = ref(name)
            for s in (PROOF_URL, '"Paid Search (Google Ads)"', 'intent line', 'both sections', '"Direct"',
                      'value blocks only when set'):
                self.assertIn(s, text, f'{name}: {s}')
        self.assertIn('both emails end with the linked agency badge', ref('phase-steps.md'))

    def test_old_standard_gone(self):
        texts = [('SKILL.md', flat(self.skill))] + [(n, ref(n)) for n in
                                                    ('nextjs.md', 'wordpress.md', 'phase-steps.md', 'qa.md', 'live.md')]
        for name, text in texts:
            for s in OLD:
                self.assertNotIn(s, text, f'{name}: {s}')

    def test_skill_rule_and_size(self):
        s = flat(self.skill)
        self.assertIn('every lead email has the intent line and both attribution sections', s)
        self.assertIn('`references/wordpress.md` (convert-to-wordpress 0.16.0 or later)', s)
        self.assertLessEqual(len(self.skill.encode('utf-8')), SIZE_070)

    def test_version(self):
        self.assertEqual(json.loads(read(REPO, '.claude-plugin', 'plugin.json'))['version'], '0.8.0')
        self.assertIn('## [0.8.0] - 2026-12-11', read(REPO, 'CHANGELOG.md'))


if __name__ == '__main__':
    unittest.main()
