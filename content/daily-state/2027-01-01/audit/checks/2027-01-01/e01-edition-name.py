import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e01-edition-name', 'artifact': 'episode', 'type': 'attribution', 'story': 'Edition', 'quote': 'Daily State of AI'}


def check(ctx):
    return ctx.need(None, None, 'The snapshots do not establish the program title.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
