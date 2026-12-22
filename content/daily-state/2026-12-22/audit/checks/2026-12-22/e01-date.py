import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e01-date', 'artifact': 'episode', 'type': 'number', 'story': 'Daily briefing', 'quote': 'Tuesday, December 22nd, 2026'}


def check(ctx):
    return ctx.require('framing', r'\bTuesday.{0,4}December 22(?:nd)?,? 2026\b', note='The snapshot URL dates the scan but does not state its weekday or the episode date.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
