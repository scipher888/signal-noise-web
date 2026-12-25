import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e181-next-episode', 'artifact': 'episode', 'type': 'attribution', 'story': 'Sign-off', 'quote': 'we will see you tomorrow'}


def check(ctx):
    return ctx.need(None, None, 'Need an episode schedule to verify this promise.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
