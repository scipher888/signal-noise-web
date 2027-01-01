import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e116-river-gpu-count', 'artifact': 'episode', 'type': 'number', 'story': 'River one', 'quote': 'on two thousand three hundred four GB three hundred GPUs'}


def check(ctx):
    return ctx.require('river', r'across 2,304 NVIDIA GB300 GPUs')


if __name__ == '__main__':
    run_cli(CLAIM, check)
