import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-router-size', 'artifact': 'episode', 'type': 'number', 'story': 'Ajax and Odysseus', 'quote': 'a zero point eight billion parameter tool router'}


def check(ctx):
    return ctx.require('pewdiepie', r'Tool Router: a 0\.8B model offers')


if __name__ == '__main__':
    run_cli(CLAIM, check)
