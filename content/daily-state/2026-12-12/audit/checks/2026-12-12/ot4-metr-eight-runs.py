import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot4-metr-eight-runs', 'artifact': 'takeaways', 'type': 'objection', 'story': 'METR case studies', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'eight cyber runs')
    return ctx.ok('framing', q) if ctx.art_has(r'\b(?:eight|8)\s+(?:cyber )?runs\b') else ctx.fail('framing', q, 'State that the cyber result comes from eight runs.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
