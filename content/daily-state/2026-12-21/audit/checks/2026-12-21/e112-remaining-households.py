import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e112-remaining-households', 'artifact': 'episode', 'type': 'number', 'story': 'AI household spending', 'quote': 'the remaining ninety-four percent of households'}


def check(ctx):
    return ctx.require('a16z', r'6% of households leaves 94% of households left to go', r'6\.1% of US households \(in PNC.s sample\)', note='Rounded complement within the PNC sample.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
