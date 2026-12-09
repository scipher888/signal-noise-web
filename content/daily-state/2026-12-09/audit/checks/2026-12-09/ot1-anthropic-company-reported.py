import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot1-anthropic-company-reported', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Workload Authorization Grants', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported product update and open-standard announcement')
    if not q: return ctx.need('framing', None, 'Missing Anthropic framing.')
    if not ctx.art_has(r'Anthropic (?:announced|reports|says).{0,100}(?:Workload Authorization Grants?|WAG)|(?:WAG|Workload Authorization Grants?).{0,100}(?:company-reported|first-party announcement|Anthropic.s announcement)'): return ctx.fail('framing', q, 'Attribute the update to Anthropic’s own announcement.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
