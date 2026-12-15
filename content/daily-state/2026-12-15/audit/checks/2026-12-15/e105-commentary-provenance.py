import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e105-commentary-provenance', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Commentary', 'quote': "Gemini's unresearched, weights-only take"}


def check(ctx):
    return ctx.need(None, None, 'Verify the commentary model identity and whether retrieval or research was used from production records.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
