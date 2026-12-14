import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e131-random-matrix-date', 'artifact': 'episode', 'type': 'number', 'story': 'AI math synthesis', 'quote': 'random matrices met prime numbers in the nineteen seventies'}


def check(ctx):
    return ctx.require('mtslive', r'random matrices.*prime numbers.*1970s|prime numbers.*random matrices.*1970s')


if __name__ == '__main__':
    run_cli(CLAIM, check)
