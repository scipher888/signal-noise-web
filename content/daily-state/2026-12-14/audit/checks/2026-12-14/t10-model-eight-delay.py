import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't10-model-eight-delay', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Anthropic risk update', 'quote': 'a delay to Model 8 pretraining until January'}


def check(ctx):
    q = ctx.find('thezvi', r'what I presume would be Model 8')
    return ctx.fail('thezvi', q, 'Anthropic confirms the January delay for its next frontier model, not the Model 8 designation.') if q and ctx.absent('amodei', r'delayed pretraining.*Model 8.*until January') else ctx.require('amodei', r'delayed pretraining.*Model 8.*until January')


if __name__ == '__main__':
    run_cli(CLAIM, check)
