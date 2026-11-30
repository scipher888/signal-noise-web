import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-reclaim', 'artifact': 'episode', 'type': 'number', 'story': 'Selune', 'quote': 'reclaim finished cells in a quarter of a second'}


def check(ctx):
    return ctx.support_or_contradict('iohk_charles', r'collector reclaims each cell in a quarter of a second', r'collector reclaims each cell in about a quarter of a second', 'The creator gives an approximate, not fixed, time per cell.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
