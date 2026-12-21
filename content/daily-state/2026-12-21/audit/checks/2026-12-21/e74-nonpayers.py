import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e74-nonpayers', 'artifact': 'episode', 'type': 'number', 'story': 'AI household spending', 'quote': 'ninety-four percent of households pay nothing'}


def check(ctx):
    return ctx.require('a16z', r'6% of households leaves 94% of households left to go', r'6\.1% of US households \(in PNC.s sample\) were paying for AI', note='Rounded complement for the sample; “nothing” refers to paid AI in these data.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
