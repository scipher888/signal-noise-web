import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e85-constrained-decoding', 'artifact': 'episode', 'type': 'comparison', 'story': 'Weight-space programming', 'quote': 'matching zero-training constrained decoding'}


def check(ctx):
    return ctx.require('weight', r'the gains from constrained decoding, which needs no training and modifies no weights, match those of WSP')


if __name__ == '__main__':
    run_cli(CLAIM, check)
