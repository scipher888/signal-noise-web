import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e123-split-outcome', 'artifact': 'episode', 'type': 'opinion', 'story': 'Willison review commentary', 'quote': 'I am genuinely split on the net outcome'}


def check(ctx):
    return ctx.need(None, None, 'Speaker’s personal judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
