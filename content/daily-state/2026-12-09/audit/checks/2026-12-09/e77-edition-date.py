import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-edition-date', 'artifact': 'episode', 'type': 'number', 'story': 'Daily State of AI', 'quote': 'Wednesday, December 9th, 2026'}


def check(ctx):
    return ctx.require('framing', r'Wednesday,\s+December\s+9(?:th)?,\s+2026', note='Need an edition-date sentence; December 8 story dates or a snapshot URL cannot establish it.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
