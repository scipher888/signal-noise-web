import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e82-fcs', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Weight-space programming', 'quote': 'Using a Format-Content Split metric'}


def check(ctx):
    return ctx.require('weight', r'introducing the Format-Content Split \(FCS\) to disentangle recovering unparsed correct answers from genuine content improvements')


if __name__ == '__main__':
    run_cli(CLAIM, check)
