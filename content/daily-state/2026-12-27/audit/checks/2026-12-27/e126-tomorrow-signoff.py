import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e126-tomorrow-signoff', 'artifact': 'episode', 'type': 'attribution', 'story': 'Edition', 'quote': 'we will see you tomorrow'}


def check(ctx):
    return ctx.need(None, None, 'No publication schedule is supplied; this is a sign-off.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
