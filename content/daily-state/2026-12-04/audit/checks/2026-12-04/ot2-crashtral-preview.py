import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot2-crashtral-preview', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Crashtral', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'pre-release preview with Stellantis and TCS evaluations underway')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:previewed|pre-release preview|early preview)[^.!?]{0,100}(?:Crashtral|Mistral Crash Dynamics)|Crashtral[^.!?]{0,100}(?:early preview|pre-release preview)') else ctx.fail('framing', q, 'Identify Crashtral as a preview.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
