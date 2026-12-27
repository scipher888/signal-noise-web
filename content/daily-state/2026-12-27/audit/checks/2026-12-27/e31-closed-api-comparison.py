import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-closed-api-comparison', 'artifact': 'episode', 'type': 'comparison', 'story': 'Nvidia strategy', 'quote': 'closed APIs still win on messy, unverified tasks'}


def check(ctx):
    return ctx.require('nvidia2', r'Closed frontier APIs still win whenever the problem is messy, open-ended, or lacks a clean verification loop', note='Supports Copes’s assessment, not a universal benchmark result.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
