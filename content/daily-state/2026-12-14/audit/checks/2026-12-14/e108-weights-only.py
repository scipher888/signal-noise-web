import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e108-weights-only', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Daily briefing', 'quote': 'unresearched, weights-only'}


def check(ctx):
    return ctx.require('framing', r'unresearched.*weights.only', note='Requires provenance showing no retrieval or external research.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
