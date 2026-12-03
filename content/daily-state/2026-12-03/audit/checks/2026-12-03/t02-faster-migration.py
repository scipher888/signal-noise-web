import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-faster-migration', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Post-quantum migration', 'quote': 'faster migration to post-quantum cryptography'}


def check(ctx):
    return ctx.require('pqc', r'accelerate the nation.s transition to a post-quantum cryptography readiness posture', r'the Administration has further accelerated this effort')


if __name__ == '__main__':
    run_cli(CLAIM, check)
