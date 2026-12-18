import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e88-catalog-payoff', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude Conjectures', 'quote': 'one validated enzyme or pathway easily pays for the whole catalog'}


def check(ctx):
    return ctx.need(None, None, 'Speculative economic payoff.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
