import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e116-over-two-years', 'artifact': 'episode', 'type': 'number', 'story': 'Closed AI harnesses commentary', 'quote': 'for over two years'}


def check(ctx):
    return ctx.require('closed', r'Claude.s apps sent chat titles to Sift for more than two years', note='Duration of title sharing generally.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
