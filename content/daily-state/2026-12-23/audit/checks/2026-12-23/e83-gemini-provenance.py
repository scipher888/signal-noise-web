import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e83-gemini-provenance', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Daily State of AI', 'quote': "Gemini's unresearched, weights-only take"}


def check(ctx):
    return ctx.need(None, None, 'Generation logs are required to verify model provenance and whether retrieval was disabled.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
