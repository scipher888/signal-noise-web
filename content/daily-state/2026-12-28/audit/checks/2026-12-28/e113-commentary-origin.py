import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e113-commentary-origin', 'artifact': 'episode', 'type': 'attribution', 'story': 'Commentary framing', 'quote': "Gemini's unresearched, weights-only take"}


def check(ctx):
    return ctx.need(None, None, 'Verify the commentary’s model provenance and generation settings from production records.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
