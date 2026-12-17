import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-torrez', 'artifact': 'episode', 'type': 'attribution', 'story': 'Four-state lawsuit', 'quote': 'New Mexico Attorney General Raul Torrez argued social media veterans cannot police themselves'}


def check(ctx):
    return ctx.require('four', r'New Mexico Attorney General Raúl Torrez', r'same people who were at the forefront.*social media.*cannot rely on them to police themselves')


if __name__ == '__main__':
    run_cli(CLAIM, check)
