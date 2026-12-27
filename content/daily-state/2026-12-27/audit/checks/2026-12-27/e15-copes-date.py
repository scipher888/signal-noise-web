import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-copes-date', 'artifact': 'episode', 'type': 'number', 'story': 'Nvidia strategy', 'quote': "Flavio Copes's December twenty-sixth analysis"}


def check(ctx):
    return ctx.require('nvidia2', r'By Flavio\s*Dec 26, 2026')


if __name__ == '__main__':
    run_cli(CLAIM, check)
