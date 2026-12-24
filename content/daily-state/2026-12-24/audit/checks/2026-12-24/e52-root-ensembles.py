import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-root-ensembles', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR audit', 'quote': 'ensembles running commands as root inside their security boundary'}


def check(ctx):
    return ctx.require('metr', r'ensembles.*(?:run|execut)\w*.*as root.*(?:security boundary|sandbox)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
