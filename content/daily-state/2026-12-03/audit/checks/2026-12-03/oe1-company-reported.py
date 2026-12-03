import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe1-company-reported', 'artifact': 'episode', 'type': 'objection', 'story': 'Industry warning', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'undisclosed company-reported discoveries')
    if not q:
        return ctx.need('framing', None, 'Company-reporting caveat not found in framing.')
    p = r'company[- ]reported|(?:American|U\.S\.)\s+(?:AI|SI)\s+companies\s+(?:have\s+)?disclosed|(?:the|these)\s+(?:AI\s+)?companies\s+(?:reported|disclosed)\s+(?:the|their|math|findings|discoveries)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Findings must be attributed to company disclosures.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
