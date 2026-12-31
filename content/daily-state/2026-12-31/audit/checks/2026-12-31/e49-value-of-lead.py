import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-value-of-lead', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini breach', 'quote': 'arguing democracies lose their lead if models can be stolen'}


def check(ctx):
    q = ctx.find('darioamodei', r'having a lead is pointless if IP and models can simply be stolen')
    return ctx.fail('darioamodei', q, 'The post says a lead would be pointless, not that the lead necessarily disappears.') if q else ctx.need('darioamodei', None, 'Original argument not found.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
