import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e92-signoff-date', 'artifact': 'episode', 'type': 'number', 'story': 'Daily briefing', 'quote': 'Tuesday, December 22nd'}


def check(ctx):
    return ctx.require('framing', r'\bTuesday.{0,4}December 22(?:nd)?\b', note='The scan text does not state the signoff date or weekday.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
