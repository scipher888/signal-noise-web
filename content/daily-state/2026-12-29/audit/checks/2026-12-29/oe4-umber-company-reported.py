import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe4-umber-company-reported', 'artifact': 'episode', 'type': 'objection', 'story': 'Umber Finch', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'verification_status: company_reported')
    return ctx.ok('framing', q) if ctx.art_has(r"(?:Anthropic(?:'s Help Center)? (?:says|said|reports|reported|disclosed|disclosure)|according to Anthropic|company-reported)[^.!?]{0,150}(?:Umber Finch|fraud.prevention|desktop|test)") else ctx.fail('framing', q, 'Identify the test details as coming from Anthropic’s own disclosure.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
