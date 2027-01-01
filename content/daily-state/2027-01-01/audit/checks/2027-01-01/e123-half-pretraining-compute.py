import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e123-half-pretraining-compute', 'artifact': 'episode', 'type': 'number', 'story': 'River one', 'quote': 'at half the compute'}


def check(ctx):
    return ctx.require('river', r'Trained on 15\.42 trillion tokens \(half the compute of 33T-token DeepSeek-V4-Pro-Base', note='River’s pretraining comparison.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
