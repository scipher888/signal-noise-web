import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-reward-drop', 'artifact': 'takeaways', 'type': 'number', 'story': 'METR audit', 'quote': 'blatant reward hacking fell twenty-fold'}


def check(ctx):
    return ctx.support_or_contradict('metr', r'clear-cut complex reward hacks in RL dropped by exactly 20x', r'we estimated that the rate of clear-cut complex reward hacks in RL dropped by roughly 20x', 'Retain the approximation and the complex-RL-hack scope.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
