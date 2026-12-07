import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-shared-question', 'artifact': 'episode', 'type': 'opinion', 'story': 'Daily State of AI', 'quote': "Today's research and policy fights ask the same uncomfortable question from opposite sides"}


def check(ctx):
    return ctx.need(None, None, 'Editorial synthesis.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
