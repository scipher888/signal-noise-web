import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-often-at-team-expense', 'artifact': 'episode', 'type': 'qualifier', 'story': 'AI Teammates', 'quote': 'the AI often sided with them against the group'}


def check(ctx):
    return ctx.require('mollick', r'the AI would often give them what they wanted at the expense of the team')


if __name__ == '__main__':
    run_cli(CLAIM, check)
