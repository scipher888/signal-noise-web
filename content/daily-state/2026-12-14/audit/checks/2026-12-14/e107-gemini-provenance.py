import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e107-gemini-provenance', 'artifact': 'episode', 'type': 'attribution', 'story': 'Daily briefing', 'quote': "Gemini's unresearched, weights-only take"}


def check(ctx):
    return ctx.require('framing', r'Gemini.*unresearched.*weights.only', note='Verify generation records, not model identity alone.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
