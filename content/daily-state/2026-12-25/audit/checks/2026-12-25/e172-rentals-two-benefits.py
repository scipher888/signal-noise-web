import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e172-rentals-two-benefits', 'artifact': 'episode', 'type': 'opinion', 'story': 'Nvidia pivot', 'quote': 'Renting high-end chips solves two problems at once'}


def check(ctx):
    return ctx.need('nvidia', ctx.find('nvidia', r'monitored for its entire life, a shift he hopes builds'), 'The interview states intended benefits, not demonstrated solutions.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
