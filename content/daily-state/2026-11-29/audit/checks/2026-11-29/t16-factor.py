import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't16-factor', 'artifact': 'takeaways', 'type': 'number', 'story': 'METR report request', 'quote': '1.3 to 3 times'}


def check(ctx):
    return ctx.require('uk', r'speed up further by a factor of 1\.3 to 3\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)
