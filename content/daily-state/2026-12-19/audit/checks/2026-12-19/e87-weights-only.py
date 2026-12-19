import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e87-weights-only', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Daily State of AI', 'quote': "Gemini's unresearched, weights-only take"}


def check(ctx):
    return ctx.need(None, None, 'Requires provenance for the generation process; the story snapshots cannot establish whether research or tools were used.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
