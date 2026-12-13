import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-pi-and-e', 'artifact': 'episode', 'type': 'qualifier', 'story': 'AI math manuscripts', 'quote': 'on numbers like pi and e'}


def check(ctx):
    return ctx.require('harshit_io777', r'claiming to have proved.*no polynomial equation with integer coefficients can relate π and e')


if __name__ == '__main__':
    run_cli(CLAIM, check)
