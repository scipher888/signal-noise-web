import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e73-overlap', 'artifact': 'episode', 'type': 'number', 'story': 'AI household spending', 'quote': 'ten point four percent multi-subscription overlap'}


def check(ctx):
    return ctx.require('a16z', r'10\.4% of 6\.1% means that just ~0\.6% of households are paying for more than one AI vendor', note='10.4% is among paying households.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
