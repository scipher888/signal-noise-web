import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e94-gemini-provenance', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Gemini commentary', 'quote': "Gemini's unresearched, weights-only take"}


def check(ctx):
    return ctx.need(None, None, 'Verifying generation settings and lack of research requires provenance outside these snapshots.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
