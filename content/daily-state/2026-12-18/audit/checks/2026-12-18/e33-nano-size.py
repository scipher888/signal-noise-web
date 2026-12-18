import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-nano-size', 'artifact': 'episode', 'type': 'number', 'story': 'NemoChonks', 'quote': 'Nano uses ninety-five billion total with seven billion active to run on a single Hopper GPU'}


def check(ctx):
    return ctx.require('mistral', r'Mistral 5 Nano delivers.*at 95B parameters \(7B active\)', r'Nano delivers.*run on a single NVIDIA Hopper GPU')


if __name__ == '__main__':
    run_cli(CLAIM, check)
