import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe3-crashtral-partner-evaluation', 'artifact': 'episode', 'type': 'objection', 'story': 'Crashtral', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'with Stellantis and TCS evaluations underway')
    if ctx.art_has(r'Stellantis[^.!?]{0,120}(?:evaluat|test)') and ctx.art_has(r'(?:Tata Consultancy Services|TCS)[^.!?]{0,120}(?:explor|feasibility|evaluat)'):
        return ctx.ok('framing', q)
    return ctx.fail('framing', q, 'Describe partner work as evaluation or feasibility, not completed validation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
