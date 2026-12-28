import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e142-closing-date', 'artifact': 'episode', 'type': 'number', 'story': 'Episode framing', 'quote': 'Monday, December twenty-eighth'}


def check(ctx):
    return ctx.require('claude', r'Published December 28, 2026', note='December 28, 2026 is a Monday; this corroborates the scan date.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
