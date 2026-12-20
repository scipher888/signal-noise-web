import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e43-release-timing', 'artifact': 'episode', 'type': 'number', 'story': 'Safety departures', 'quote': 'days before an early-2026 release'}


def check(ctx):
    return ctx.require('safety', r'About eight days before the release of a new AI model in early 2026')


if __name__ == '__main__':
    run_cli(CLAIM, check)
