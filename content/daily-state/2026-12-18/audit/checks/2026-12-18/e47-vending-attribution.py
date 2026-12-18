import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-vending-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Benchmark audit', 'quote': 'an X account claimed GPT-6.3 Astra broke the Vending Bench 2 simulation'}


def check(ctx):
    return ctx.require('luminabench', r'@LuminaBench: GPT-6\.3 Astra just broke Vending Bench 2', note='Supports attribution to the X account, not the underlying run.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
