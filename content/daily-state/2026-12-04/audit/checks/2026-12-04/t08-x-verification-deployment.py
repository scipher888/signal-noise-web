import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-x-verification-deployment', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Crashtral', 'quote': 'engineers on X asked for full solver verification and private deployment'}


def check(ctx):
    q = ctx.find('mistralai', r'did the fixed front rails get checked against a full FE solver run')
    return ctx.need('mistralai', q, 'The solver and own-environment questions appear in the replies, but the commenters’ occupations are not established.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
