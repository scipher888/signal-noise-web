import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-stellantis-evaluation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Crashtral', 'quote': 'Stellantis is evaluating Crashtral against its own crash data'}


def check(ctx):
    return ctx.require('mistral', r'Stellantis is .*evaluating Crashtral against its own crash reference data')


if __name__ == '__main__':
    run_cli(CLAIM, check)
