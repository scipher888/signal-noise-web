import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-pretraining-figure', 'artifact': 'episode', 'type': 'number', 'story': 'Pretraining costs', 'quote': 'pretraining, which adds roughly two point four three watt-hours per query so far for a recent flagship model'}


def check(ctx):
    return ctx.require('openai', r'for one recent flagship model, pretraining works out to about 2\.43 watt-hours per query so far', note='An amortized cost for one model, not a fixed increment to the reported inference median.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
