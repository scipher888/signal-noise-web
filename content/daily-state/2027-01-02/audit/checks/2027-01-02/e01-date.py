import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e01-date', 'artifact': 'episode', 'type': 'number', 'story': 'Introduction', 'quote': 'Saturday, January second, twenty twenty-seven'}


def check(ctx):
    return ctx.require('framing', r'Saturday, January (?:2|second), 2027')


if __name__ == '__main__':
    run_cli(CLAIM, check)
