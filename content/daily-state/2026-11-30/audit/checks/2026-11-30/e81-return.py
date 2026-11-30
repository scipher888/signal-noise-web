import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e81-return', 'artifact': 'episode', 'type': 'attribution', 'story': 'Daily State of AI', 'quote': 'we will be back tomorrow'}


def check(ctx):
    return ctx.need(None, None, 'A production schedule needs confirmation from the show, not a product announcement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
