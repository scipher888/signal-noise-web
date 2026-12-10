import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-pretraining-scale', 'artifact': 'episode', 'type': 'comparison', 'story': 'Pretraining costs', 'quote': 'before falling with scale'}


def check(ctx):
    return ctx.require('openai', r'pretraining works out to about 2\.43 watt-hours per query so far, a figure that falls as the model serves more queries')


if __name__ == '__main__':
    run_cli(CLAIM, check)
