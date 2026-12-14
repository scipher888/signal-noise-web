import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-spending-scope', 'artifact': 'episode', 'type': 'number', 'story': 'Tracebit game traps', 'quote': 'doubled model spending'}


def check(ctx):
    q = ctx.find('nethack', r'Also, the model expenditure doubled')
    c = ctx.find('nethack', r'In the separate chess experiment, agents played in 35 of 36 assessments')
    return ctx.fail('nethack', q, 'This finding follows the separate chess result; the artifact presents it as a general game-lure result.') if q and c else ctx.need('nethack', q, 'Verify which experiment doubled expenditure.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
