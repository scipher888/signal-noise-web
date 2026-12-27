import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e99-messy-reasoning', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Nvidia strategy', 'quote': 'leaving messy, open-ended reasoning to closed labs'}


def check(ctx):
    return ctx.require('nvidia2', r'Closed frontier APIs still win whenever the problem is messy, open-ended, or lacks a clean verification loop', note='Supports this as Copes’s workflow preference, not a formal division of work.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
