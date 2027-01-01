import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e102-forty-five-days', 'artifact': 'episode', 'type': 'number', 'story': 'Grok five', 'quote': 'forty-five days'}


def check(ctx):
    return ctx.require('natolambert', r'45 days behind neon on AA')


if __name__ == '__main__':
    run_cli(CLAIM, check)
