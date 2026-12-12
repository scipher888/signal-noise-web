import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-frontier-trend', 'artifact': 'episode', 'type': 'comparison', 'story': 'Agent calibration', 'quote': 'frontier models getting dramatically cheaper, faster, and more persistent'}


def check(ctx):
    return ctx.need('gpt', ctx.find('gpt', r'increasing the speeds at which we serve both standard and fast modes by 25%'), 'One model launch does not establish the magnitude or breadth of a frontier-wide trend.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
