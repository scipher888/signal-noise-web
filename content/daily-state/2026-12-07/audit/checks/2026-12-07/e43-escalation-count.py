import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e43-escalation-count', 'artifact': 'episode', 'type': 'number', 'story': 'Writer study', 'quote': 'four turns on sixty-five overrides'}


def check(ctx):
    return ctx.require('claude', r'four-turn escalation on 65 Claude overrides')


if __name__ == '__main__':
    run_cli(CLAIM, check)
