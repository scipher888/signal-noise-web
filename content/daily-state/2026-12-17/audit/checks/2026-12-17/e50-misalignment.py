import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-misalignment', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Four-state lawsuit', 'quote': 'despite misalignment warnings'}


def check(ctx):
    q = ctx.find('dummerspast39', r'Before GPT-6 Astra launched they were losing the ability to even read the model.s thoughts')
    return ctx.fail('dummerspast39', q, 'The shared qualifier overstates the evidence for Astra.') if q else ctx.need('dummerspast39', None, 'Verify which releases had misalignment warnings.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
