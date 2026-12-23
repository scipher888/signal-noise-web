import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-contractor', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude science backlash', 'quote': 'who begins contracting for Anthropic in January'}


def check(ctx):
    return ctx.require('anthropic', r'Ben Safdi, will begin working with Anthropic as a contractor in January 2027')


if __name__ == '__main__':
    run_cli(CLAIM, check)
