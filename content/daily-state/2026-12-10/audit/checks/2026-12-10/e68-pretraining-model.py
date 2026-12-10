import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-pretraining-model', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Pretraining costs', 'quote': 'so far for a recent flagship model'}


def check(ctx):
    return ctx.require('openai', r'for one recent flagship model, pretraining works out to about 2\.43 watt-hours per query so far')


if __name__ == '__main__':
    run_cli(CLAIM, check)
