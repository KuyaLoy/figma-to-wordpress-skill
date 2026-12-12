"""Byte caps (size tests). SKILL.md's cap is the 0.11.0 SKILL.md (17,918) plus about 1%; the reference caps are the
0.12.0 sizes plus about 3%, so text can only grow by a deliberate change here."""

SKILL_CAP = 18100
REF_CAPS = {  # references/<file>: bytes
    'qa.md': 23000,
    'qa-reader.md': 8000,
    'progress.md': 11000,
    'nextjs.md': 9200,
    'wordpress.md': 13300,
    'live.md': 3600,
    'leads-portal.md': 5000,
}
