import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e140-tomorrow-signoff', 'artifact': 'episode', 'type': 'attribution', 'story': 'Daily briefing', 'quote': 'we will see you tomorrow'}


def check(ctx):
    return ctx.need(None, None, 'A sign-off is not evidence of the next episode’s release.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
