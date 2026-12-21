import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e128-tomorrow', 'artifact': 'episode', 'type': 'attribution', 'story': 'Daily State of AI', 'quote': 'we will see you tomorrow'}


def check(ctx):
    return ctx.need(None, None, 'Sign-off or future schedule commitment; no schedule source is provided.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
