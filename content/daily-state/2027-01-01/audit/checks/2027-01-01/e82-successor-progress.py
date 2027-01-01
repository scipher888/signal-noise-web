import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e82-successor-progress', 'artifact': 'episode', 'type': 'number', 'story': 'Grok five', 'quote': 'thirty-five percent through pretraining'}


def check(ctx):
    return ctx.require('spacexsi2', r'a 3\.6T-parameter looped model is already 35% through an 18-day pre-training run')


if __name__ == '__main__':
    run_cli(CLAIM, check)
