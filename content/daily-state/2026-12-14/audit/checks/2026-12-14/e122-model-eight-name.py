import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e122-model-eight-name', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Amodei and Model 7', 'quote': 'delaying Model 8 pretraining'}


def check(ctx):
    q = ctx.find('thezvi', r'what I presume would be Model 8')
    return ctx.fail('thezvi', q, 'The artifact states a presumed designation as confirmed.') if q and ctx.absent('amodei', r'delayed pretraining.*Model 8') else ctx.require('amodei', r'delayed pretraining.*Model 8')


if __name__ == '__main__':
    run_cli(CLAIM, check)
