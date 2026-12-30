import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e110-gemini-editorial-process', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Editorial framing', 'quote': "Gemini's unresearched, weights-only take"}


def check(ctx):
    return ctx.need(None, None, 'The source snapshots do not document how the editorial take was produced or what it covered.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
