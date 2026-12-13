import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-compilation', 'artifact': 'episode', 'type': 'qualifier', 'story': 'AI math manuscripts', 'quote': 'Even when Lean compiles'}


def check(ctx):
    return ctx.require('hn', r'verify that the lean proof reflects what you set out to prove.*just because a program compiles')


if __name__ == '__main__':
    run_cli(CLAIM, check)
