import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e119-infrastructure-trend', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Closed AI harnesses commentary', 'quote': 'Security-critical developer infrastructure rarely stays opaque once silent telemetry breaks trust'}


def check(ctx):
    return ctx.need(None, None, 'The frequency claim needs historical evidence and a defined comparison set.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
