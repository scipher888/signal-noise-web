import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e57-permission-volume', 'artifact': 'episode', 'type': 'number', 'story': 'Agent scaling', 'quote': 'one team triggered over sixty-one thousand permission checks in a day'}


def check(ctx):
    return ctx.require('anthropic', r'In one day, the team asked another agent for permission 61,435 times')


if __name__ == '__main__':
    run_cli(CLAIM, check)
