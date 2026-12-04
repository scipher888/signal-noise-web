import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't01-mistral-preview', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Crashtral', 'quote': 'Mistral previewed Crashtral'}


def check(ctx):
    return ctx.require('mistral', r'Crashtral is part of Mistral.s specialized.*available as an early preview')


if __name__ == '__main__':
    run_cli(CLAIM, check)
