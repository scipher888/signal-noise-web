import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot1-ergo-company-reported', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Amazon Ergo', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported product page, pricing, and relative open-weight benchmark claims')
    if not ctx.art_has(r'\b(?:company|Amazon|AWS|developer)[- ]reported\s+(?:(?:coding|performance)\s+)?benchmarks?\b|\bAmazon reports\b[^.!?]{0,100}\b(?:benchmarks?|tests|ranks)\b'):
        return ctx.fail('framing', q, 'Identify the Ergo benchmark evidence as company-reported.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
