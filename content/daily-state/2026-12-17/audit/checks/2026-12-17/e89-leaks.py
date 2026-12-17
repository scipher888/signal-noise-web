import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e89-leaks', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Requesty benchmark', 'quote': 'four tasks flagged for possible git-history leaks'}


def check(ctx):
    return ctx.require('deepseek', r'flags tasks where the agent may have seen the answer, for example by finding the reference change in git history', r'1214 had 4 flagged tasks', note='Git history is a possible mechanism, not a confirmed leak.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
