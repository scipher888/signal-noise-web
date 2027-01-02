import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-june-build', 'artifact': 'episode', 'type': 'number', 'story': 'Closed AI harnesses', 'quote': 'June second builds'}


def check(ctx):
    return ctx.require('closed2', r'The earliest verified release containing the dedicated raw-diff analytics implementation was 26\.601\.20914 \(June 2, 2026\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
