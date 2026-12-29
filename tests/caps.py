"""Byte caps (size tests). SKILL.md's cap is the 0.14.0 SKILL.md (17,650, trimmed 5% under 0.13.0) plus about 1%;
the reference caps are the 0.12.0 sizes plus about 3%, so text can only grow by a deliberate change here."""

SKILL_CAP = 17690  # 0.19.0: 17,631 with lean rule 10; 0.14.0: trimmed to 17,650 after the go-live finish, the lead-email standard and DRY/KISS/SOLID
REF_CAPS = {  # references/<file>: bytes
    'qa.md': 23900,  # 0.18.1: 22,949 + the three shared QA blocks (markers, the Paperwork line), duplicates cut
    'qa-reader.md': 8540,  # 0.14.0: 8,290 + the lead-email standard and the copied-block check
    'progress.md': 11300,  # 0.13.0: + the context watch inside long steps
    'nextjs.md': 9200,
    'wordpress.md': 13800,  # 0.15.0: 13,590 + the mega menu, images and login page pointers (item 45-47); 0.18.0: + the
                            # location pages pointer (item 50)
    'live.md': 3700,  # 0.15.0: 3,644 + the hidden login and Wordfence in the go-live summary (item 47)
    'leads-portal.md': 5000,
}
