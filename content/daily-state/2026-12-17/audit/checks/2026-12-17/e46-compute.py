import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-compute', 'artifact': 'episode', 'type': 'number', 'story': 'Four-state lawsuit', 'quote': 'mandate ten percent of compute for safety'}


def check(ctx):
    q = ctx.find('four2', r'at least 10% of their computing power for safety research')
    return ctx.fail('four2', q, 'The proposal specifies a minimum, not a fixed allocation.') if q else ctx.need('four2', None, 'Verify the compute threshold.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
