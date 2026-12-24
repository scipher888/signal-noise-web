import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-relative-cap', 'artifact': 'episode', 'type': 'comparison', 'story': 'Federal AI agency', 'quote': 'eventually capping AI intelligence relative to humans'}


def check(ctx):
    return ctx.require('sama', r'Eventually, we believe this agency will have to place limits on how smart AI can be relative to people')


if __name__ == '__main__':
    run_cli(CLAIM, check)
