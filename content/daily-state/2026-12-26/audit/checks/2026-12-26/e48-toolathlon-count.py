import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-toolathlon-count', 'artifact': 'episode', 'type': 'number', 'story': 'Ling-3.3-flash', 'quote': 'twenty-eight of one hundred eight Toolathlon tasks'}


def check(ctx):
    return ctx.require('ling', r'28 of Toolathlon.s 108 tasks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
