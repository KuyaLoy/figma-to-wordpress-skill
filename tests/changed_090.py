"""The next release: text added on purpose. Global values (convert-to-wordpress's Theme Settings > Global values, the
landing-page starter's `values` and `applyTokens()`): wordpress.md and nextjs.md get one bullet each; live.md gets
the Nova go-live check. Nothing is removed, so the changed lines stay 0.8.0's. Older "nothing lost" tests apply these
(after 0.8.0's) before comparing."""
from changed_080 import CHANGED_LINES, apply_changes, apply_refs_080  # noqa: F401 (re-exported)

# Reference blocks: file name -> ((old, new), ...), applied to the 0.8.0 text.
REF_BLOCKS_090 = {
    'wordpress.md': [(
        '- Field names editors understand (labels in plain words, instructions where needed, defaults from Figma).\n',
        '- Global values (phone, email, prices, hours): the kit\'s, as they are (Theme Settings > Global values). '
        'Content and\n'
        '  Yoast text write `{phone}`, never the typed value; the theme\'s `AGENTS.md` lists the names.\n'
        '- Field names editors understand (labels in plain words, instructions where needed, defaults from Figma).\n')],
    'nextjs.md': [(
        '- Images: `next/image` with the real `width` and `height`,',
        '- Global values (phone, email, prices, hours): the landing-page starter\'s, copied as they are: `values` in\n'
        '  `src/content/site.ts` and `applyTokens()` (`src/lib/tokens.ts`). Content and metadata write `{phone}`, '
        'never the\n'
        '  typed value.\n'
        '- Images: `next/image` with the real `width` and `height`,')],
    'live.md': [(
        '- **Next.js:** deploy where the task says',
        '- **Nova (WordPress):** at go-live, convert-to-wordpress\'s `scripts/report/nova-ready.py` on the live '
        'address; the\n'
        '  go-live report says "Nova: <lead> connects and confirms." Never install Nova or say it is connected.\n'
        '- **Next.js:** deploy where the task says')],
}


def apply_refs_090(name, text):
    """An older reference file (0.5.0 or later) as the next release words it."""
    text = apply_refs_080(name, text)
    for a, b in REF_BLOCKS_090.get(name, ()):
        text = text.replace(a, b)
    return text
