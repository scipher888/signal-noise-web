import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-leading-edge-logic', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Chip export controls', 'quote': 'struggles on leading-edge logic'}


def check(ctx):
    return ctx.require('ramez', r'China.*struggl.*leading[- ]edge logic', note='The hardware replies are absent.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
