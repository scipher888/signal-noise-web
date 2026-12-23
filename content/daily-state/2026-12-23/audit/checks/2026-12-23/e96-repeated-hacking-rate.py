import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e96-repeated-hacking-rate', 'artifact': 'episode', 'type': 'number', 'story': 'METR Anthropic audit', 'quote': 'Cutting blatant reward hacking twenty-fold'}


def check(ctx):
    return ctx.support_or_contradict('metr', r'clear-cut complex reward hacks in RL dropped by exactly 20x', r'we estimated that the rate of clear-cut complex reward hacks in RL dropped by roughly 20x', 'The estimate is approximate and scoped to clear-cut complex RL hacks.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
