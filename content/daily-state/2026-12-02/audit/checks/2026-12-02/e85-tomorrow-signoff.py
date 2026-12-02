import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e85-tomorrow-signoff', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Daily State of AI', 'quote': 'we will see you tomorrow'}


def check(ctx):
    return ctx.need(None, None, 'Verify the next episode’s schedule; the supplied sources do not document it.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
