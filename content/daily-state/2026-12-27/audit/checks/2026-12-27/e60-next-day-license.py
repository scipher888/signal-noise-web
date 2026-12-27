import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-next-day-license', 'artifact': 'episode', 'type': 'attribution', 'story': 'No Claude license', 'quote': 'A developer published MITNC the next day'}


def check(ctx):
    return ctx.require('coinbureau', r'It started on December 18', r'One day later, a developer published the "NO CLAUDE" license')


if __name__ == '__main__':
    run_cli(CLAIM, check)
