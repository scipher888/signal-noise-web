import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e78-the-enemy', 'artifact': 'episode', 'type': 'quote', 'story': 'Open versus closed', 'quote': 'the enemy'}


def check(ctx):
    return ctx.require('ezradulis', r'Edward Snowden says ChatGPT is "the enemy"')


if __name__ == '__main__':
    run_cli(CLAIM, check)
