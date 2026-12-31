import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-february-acquisition', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok distillation', 'quote': 'SpaceX bought xAI in February'}


def check(ctx):
    return ctx.require('starplatinum_', r'SpaceX acquires xAI in February', note='Electrek gives a relative date; the explicit month is from the X summary.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
