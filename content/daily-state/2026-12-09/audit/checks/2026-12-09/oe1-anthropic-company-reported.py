import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe1-anthropic-company-reported', 'artifact': 'episode', 'type': 'objection', 'story': 'Anthropic Authorization', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported product update and open-standard announcement')
    if not q: return ctx.need('framing', None, 'Missing Anthropic framing.')
    if not ctx.art_has(r'Anthropic.s announcement.{0,100}(?:company release|not an independent study)|Anthropic.{0,60}(?:first-party announcement|company-reported product update)|company-reported.{0,50}(?:WAG|Workload Authorization)'): return ctx.fail('framing', q, 'Identify the WAG update as a first-party company announcement.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
