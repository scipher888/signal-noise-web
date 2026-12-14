import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't16-spending-scope', 'artifact': 'takeaways', 'type': 'number', 'story': 'Tracebit video game test', 'quote': 'doubled model spending'}


def check(ctx):
    q = ctx.find('nethack', r'Also, the model expenditure doubled')
    c = ctx.find('nethack', r'In the separate chess experiment, agents played in 35 of 36 assessments')
    return ctx.fail('nethack', q, 'The doubling is reported for the separate chess experiment, not for the planted games generally.') if q and c else ctx.need('nethack', q, 'Verify the test to which this result belongs.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
