import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-tomorrow-signoff', 'artifact': 'episode', 'type': 'attribution', 'story': 'Daily State of AI', 'quote': 'we will see you tomorrow'}


def check(ctx):
    return ctx.need(None, None, 'Editorial sign-off or promise; supplied story sources do not establish the next publication date.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
