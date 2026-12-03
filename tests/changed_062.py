"""0.6.2: SKILL.md text changed on purpose: rule 14 names hallmark too (impeccable, unslop-anything or hallmark never
on a 1:1 build), and rule 11 says "(clock time)" so SKILL.md does not grow. Older "nothing lost" tests apply these
(after 0.6.0's and 0.6.1's) before comparing."""
from changed_061 import CHANGED_LINES as CHANGED_LINES_061, apply_061
from changed_060 import apply_060

BLOCKS_062 = (
    ('    continue by myself when it finishes.` (the time from the clock); a real stop never says RUNNING, it says what it\n',
     '    continue by myself when it finishes.` (clock time); a real stop never says RUNNING, it says what it\n'),
    ('14. **1:1 build:** never load or follow impeccable or unslop-anything; the source design is the spec.\n',
     '14. **1:1 build:** never load or follow impeccable, unslop-anything or hallmark; the source design is the spec.\n'),
)


def apply_062(text):
    """An older SKILL.md (or its Rules section), already as 0.6.1 words it, as 0.6.2 words it."""
    for a, b in BLOCKS_062:
        text = text.replace(a, b)
    return text


def apply_changes(text):
    """An older SKILL.md (or its Rules section) as the current release words it."""
    return apply_062(apply_061(apply_060(text)))


LINES_062 = {line.strip() for a, b in BLOCKS_062 for line in a.splitlines()
             if line.strip() and line.strip() not in {x.strip() for x in b.splitlines()}}
CHANGED_LINES = CHANGED_LINES_061 | LINES_062
