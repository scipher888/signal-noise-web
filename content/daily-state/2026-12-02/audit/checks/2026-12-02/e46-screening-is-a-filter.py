import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-screening-is-a-filter', 'artifact': 'episode', 'type': 'comparison', 'story': 'CellGemma', 'quote': 'virtual screening is a filter rather than a verdict'}


def check(ctx):
    return ctx.require('googledeepmind', r'Virtual screening is a filter, not a verdict')


if __name__ == '__main__':
    run_cli(CLAIM, check)
