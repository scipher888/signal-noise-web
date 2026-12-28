import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e102-exercises', 'artifact': 'episode', 'type': 'number', 'story': 'Riemann eight K and Qwen', 'quote': 'four thousand seven hundred eighty-two exercises'}


def check(ctx):
    return ctx.require('riemann', r'8,058 proof demonstrations for 4,782 exercises')


if __name__ == '__main__':
    run_cli(CLAIM, check)
