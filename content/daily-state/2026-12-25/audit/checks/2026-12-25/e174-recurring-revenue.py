import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e174-recurring-revenue', 'artifact': 'episode', 'type': 'comparison', 'story': 'Nvidia pivot', 'quote': 'turning cyclical hardware sales into recurring revenue'}


def check(ctx):
    return ctx.need('nvidia', ctx.find('nvidia', r'a shift he hopes builds “one of the largest recurring revenues businesses in the world”'), 'The source supports a hope, not an observed revenue transition or sales cyclicality.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
