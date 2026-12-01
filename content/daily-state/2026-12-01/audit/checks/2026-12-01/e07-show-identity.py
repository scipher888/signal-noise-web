import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-show-identity', 'artifact': 'episode', 'type': 'attribution', 'story': 'Daily State of AI', 'quote': 'This is the Daily State of AI'}


def check(ctx):
    return ctx.need(None, None, 'No source sentence identifies the show; check production metadata.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
