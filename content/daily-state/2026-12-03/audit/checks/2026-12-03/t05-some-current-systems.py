import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-some-current-systems', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Post-quantum migration', 'quote': 'math findings affecting some current systems'}


def check(ctx):
    return ctx.require('pqc', r'previously unsolved problems in the field of mathematics', r'disclosed discoveries that impact the security of some cryptography currently in use')


if __name__ == '__main__':
    run_cli(CLAIM, check)
