import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-metr-publication', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR review', 'quote': 'the companion evaluation from METR published in November'}


def check(ctx):
    return ctx.require('metr', r'November 5, 2026', r'METR staff performed a high-access evaluation at Anthropic')


if __name__ == '__main__':
    run_cli(CLAIM, check)
