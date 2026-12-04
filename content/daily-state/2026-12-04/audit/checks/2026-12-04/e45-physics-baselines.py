import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-physics-baselines', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Crashtral', 'quote': 'compared with baseline physics networks'}


def check(ctx):
    q = ctx.find('mistral', r'every baseline of the same size: its errors are 14% lower than the best baseline')
    return ctx.fail('mistral', q, 'The comparator for the percentages is the best same-size baseline.') if q else ctx.need('mistral', None, 'Verify the comparator.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
