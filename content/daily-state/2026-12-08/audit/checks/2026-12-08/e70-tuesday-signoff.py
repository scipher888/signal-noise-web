import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-tuesday-signoff', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Daily State of AI', 'quote': 'the Daily State of AI for Tuesday'}


def check(ctx):
    return ctx.need(None, None, 'No source sentence confirms the weekday of this episode.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
