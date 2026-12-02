"""0.6.1: SKILL.md text changed on purpose: rule 14, the 1:1 guard (impeccable and unslop-anything never on a 1:1
build), and shorter wording in rule 13 and the task-tab pointer so SKILL.md does not grow. Older "nothing lost" tests
apply these (after 0.6.0's) before comparing."""
from changed_060 import LINES_060, apply_060

BLOCKS_061 = (
    ('13. **Clean code: reusable, simple, no spaghetti.** (Learned 19 Nov 2026: a large Figma build had no bugs, but about\n'
     '    2,000 one-off values, a colour map copied about nine times, a 399-line section, Figma node IDs and ticket tags in\n'
     '    hundreds of comments, unused kit files shipped, and PHPCS passing only through ignore comments.)\n',
     '13. **Clean code: reusable, simple, no spaghetti.** (Learned 19 Nov 2026: one large build had about 2,000 one-off\n'
     '    values and PHPCS passing only through ignore comments.)\n'),
    ("    - **Kit files as shipped; checks with their output** (WordPress: the kit's rule 16, 0.9.12 or later): a kit file\n",
     "    - **Kit files as shipped; checks with their output** (WordPress: the kit's rule 16): a kit file\n"),
    ('      and ESLint pass, and the self-check finds nothing (`references/qa.md`), at every phase gate and before DONE.\n',
     '      and ESLint pass, and the self-check finds nothing (`references/qa.md`), at every phase gate and before DONE.\n'
     '14. **1:1 build:** never load or follow impeccable or unslop-anything; the source design is the spec.\n'
     '    security-and-hardening is welcome for forms and uploads; vercel-react-best-practices where the type is Next.js.\n'),
    ("In a Command Center project (handoff.md says `Mode: Command Center`) this chat is the task tab: zoho-command-center's\n",
     "In a Command Center project this chat is the task tab: zoho-command-center's\n"),
)


def apply_061(text):
    """An older SKILL.md (or its Rules section), already as 0.6.0 words it, as 0.6.1 words it."""
    for a, b in BLOCKS_061:
        text = text.replace(a, b)
    return text


def apply_changes(text):
    """An older SKILL.md (or its Rules section) as the current release words it."""
    return apply_061(apply_060(text))


LINES_061 = {line.strip() for a, b in BLOCKS_061 for line in a.splitlines()
             if line.strip() and line.strip() not in {x.strip() for x in b.splitlines()}}
CHANGED_LINES = LINES_060 | LINES_061
