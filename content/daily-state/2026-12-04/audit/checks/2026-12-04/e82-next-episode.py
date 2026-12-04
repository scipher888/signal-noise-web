import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e82-next-episode', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Closing', 'quote': 'we will see you tomorrow'}


def check(ctx):
    return ctx.need(None, None, 'Verify against the publication schedule; this is a forward-looking sign-off.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
