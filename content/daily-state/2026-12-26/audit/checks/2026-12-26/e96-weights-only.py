import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e96-weights-only', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Gemini commentary', 'quote': 'unresearched, weights-only'}


def check(ctx):
    return ctx.need(None, None, 'No prompt or tool-use trace is supplied.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
