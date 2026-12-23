import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-hacking-decline', 'artifact': 'episode', 'type': 'comparison', 'story': 'METR Anthropic audit', 'quote': 'blatant reinforcement-learning reward hacking dropped twenty-fold across recent generations'}


def check(ctx):
    return ctx.support_or_contradict('metr', r'clear-cut complex reward hacks in RL dropped by exactly 20x', r'we estimated that the rate of clear-cut complex reward hacks in RL dropped by roughly 20x', 'The figure is a rough estimate for clear-cut complex hacks.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
