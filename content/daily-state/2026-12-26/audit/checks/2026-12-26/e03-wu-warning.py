import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-wu-warning', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude protein data', 'quote': 'Stanford researcher Fang Wu warning that Claude Opus five point six silently deleted protein data'}


def check(ctx):
    return ctx.require('opus', r'researcher at Stanford named Fang Wu.*serious warning.*Claude Opus', r'Opus had silently removed full protein sequences', r'Opus 5\.6, Douglas says')


if __name__ == '__main__':
    run_cli(CLAIM, check)
