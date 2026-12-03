import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-trust-causality', 'artifact': 'episode', 'type': 'opinion', 'story': 'Public review', 'quote': 'internet encryption earned trust because anyone on earth could try to break the math in public'}


def check(ctx):
    return ctx.need('binji_x', ctx.find('binji_x', r'the only reason anyone trusts any of this math'), 'This causal explanation is commentary.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
