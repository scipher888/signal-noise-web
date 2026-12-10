import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e82-sign-off', 'artifact': 'episode', 'type': 'attribution', 'story': 'Edition sign-off', 'quote': 'we will see you tomorrow'}


def check(ctx):
    return ctx.need(None, None, 'Sign-off and future publication are not established by the sources.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
