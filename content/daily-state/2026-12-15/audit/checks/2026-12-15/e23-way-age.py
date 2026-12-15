import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-way-age', 'artifact': 'episode', 'type': 'number', 'story': 'Skydive', 'quote': 'at thirty-five'}


def check(ctx):
    return ctx.require('openai', r'Steve Way.*(?:age 35|at 35|at thirty-five|35 years old)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
