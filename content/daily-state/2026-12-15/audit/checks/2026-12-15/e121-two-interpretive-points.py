import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e121-two-interpretive-points', 'artifact': 'episode', 'type': 'number', 'story': 'Silent Earth', 'quote': 'two details cut against reading deep stewardship into it'}


def check(ctx):
    return ctx.need('silent', ctx.find('silent', r'Priors about whether a future date can be real can suppress autonomous initiative'), 'Two is the narrator’s organization of the argument, not a source statistic.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
