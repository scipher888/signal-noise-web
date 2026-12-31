import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e130-tomorrow-signoff', 'artifact': 'episode', 'type': 'attribution', 'story': 'Daily briefing', 'quote': 'we will see you tomorrow'}


def check(ctx):
    return ctx.need(None, None, 'Sign-off and future publication promise; no schedule is supplied.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
