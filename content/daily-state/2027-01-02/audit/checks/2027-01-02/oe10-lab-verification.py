import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe10-lab-verification', 'artifact': 'episode', 'type': 'objection', 'story': 'Willison review', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'individual lab claims vary in verification')
    return ctx.ok('framing', q) if ctx.art_has(r'lab claims.{0,55}(?:vary in verification|not all independently verified|vary in how well)|(?:Willison|retrospective).{0,100}(?:some claims are company-reported|not all claims are independently verified)') else ctx.fail('framing', q, 'Make clear that the lab claims in the retrospective vary in verification.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
