import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e92-gemini-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Daily briefing', 'quote': "Gemini's unresearched, weights-only take"}


def check(ctx):
    return ctx.need(None, None, 'The snapshots contain no Gemini generation or provenance record.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
