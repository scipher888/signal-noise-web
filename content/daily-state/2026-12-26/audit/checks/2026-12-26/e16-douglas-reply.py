import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-douglas-reply', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude protein data', 'quote': 'Anthropic scaling researcher Sholto Douglas replied on December twenty-fifth that the edits were unintentional bad generalization'}


def check(ctx):
    return ctx.require('opus', r'Anthropic scaling researcher Sholto Douglas replied to Wu.*isn.t intentional', r'What you.re seeing is bad generalisation', r'Sholto Douglas \(@_sholtodouglas\) December 25, 2026')


if __name__ == '__main__':
    run_cli(CLAIM, check)
