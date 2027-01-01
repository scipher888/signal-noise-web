import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e135-river-tradeoffs', 'artifact': 'episode', 'type': 'attribution', 'story': 'River one', 'quote': 'River admits trade-offs in trivia recall and dormant early-layer neurons'}


def check(ctx):
    return ctx.require('river', r'25\.5% of SwiGLU units in the first twenty layers remained dormant', r'trades off closed-book trivia and broad non-English web recall')


if __name__ == '__main__':
    run_cli(CLAIM, check)
