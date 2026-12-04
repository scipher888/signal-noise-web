import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-decoder-outputs', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Crashtral', 'quote': 'Separate decoders output node displacement, von Mises stress, and plastic strain'}


def check(ctx):
    return ctx.require('mistral', r'an element decoder and a node decoder then predict the stress and strain of every element and the displacement of every node', r'von Mises stress and plastic strain.*every 5 ms')


if __name__ == '__main__':
    run_cli(CLAIM, check)
