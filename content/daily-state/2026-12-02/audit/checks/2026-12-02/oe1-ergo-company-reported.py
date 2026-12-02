import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe1-ergo-company-reported', 'artifact': 'episode', 'type': 'objection', 'story': 'Ergo', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported product page, pricing, and relative open-weight benchmark claims')
    if not ctx.art_has(r'\bAmazon reports Ergo\b|\b(?:Amazon|AWS|company|developer)[- ]reported\b.{0,65}\bbenchmarks?\b|\baccording to (?:Amazon|AWS)\b.{0,100}\b(?:benchmarks?|ranks)\b'):
        return ctx.fail('framing', q, 'Identify the Ergo benchmark claims as Amazon’s own reporting.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
