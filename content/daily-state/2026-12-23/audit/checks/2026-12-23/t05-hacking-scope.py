import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-hacking-scope', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'METR audit', 'quote': 'blatant reward hacking'}


def check(ctx):
    return ctx.support_or_contradict('metr', r'all blatant reward hacks in RL dropped by roughly 20x', r'rate of clear-cut complex reward hacks in RL dropped by roughly 20x', 'The estimate is for the narrower category of clear-cut complex RL reward hacks.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
