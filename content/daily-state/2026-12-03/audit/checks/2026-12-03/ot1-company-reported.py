import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot1-company-reported', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Post-quantum migration', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'undisclosed company-reported discoveries')
    if not q:
        return ctx.need('framing', None, 'Company-reporting caveat not found in framing.')
    p = r'company[- ]reported|(?:American|U\.S\.)\s+(?:AI|SI)\s+companies\s+(?:have\s+)?(?:disclosed|reported)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'The findings must be described as company disclosures.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
