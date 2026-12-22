import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-gemini-provenance', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini commentary', 'quote': "Gemini's unresearched, weights-only take"}


def check(ctx):
    return ctx.need(None, None, 'Verify generation logs for model identity and whether retrieval or tools were used.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
