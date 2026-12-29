import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot4-umber-company-reported', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Umber Finch fraud test', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'verification_status: company_reported')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Anthropic (?:disclosed|reported|says|said)|according to Anthropic|company-reported)[^.!?]{0,140}(?:Umber Finch|fraud.prevention|fraud test)') else ctx.fail('framing', q, 'Identify Anthropic as the source of the fraud-test scope and privacy claims.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
