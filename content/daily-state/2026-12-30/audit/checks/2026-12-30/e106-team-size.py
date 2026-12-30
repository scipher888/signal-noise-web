import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e106-team-size', 'artifact': 'episode', 'type': 'number', 'story': 'Discovery Loop', 'quote': 'a forty-three-person startup'}


def check(ctx):
    return ctx.require('jeff', r'with a 43-person founding team', note='The number refers to the founding team, not independently verified current headcount.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
