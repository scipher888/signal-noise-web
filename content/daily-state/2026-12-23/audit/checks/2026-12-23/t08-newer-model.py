import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-newer-model', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'METR audit', 'quote': 'newer Model seven'}


def check(ctx):
    return ctx.require('metr', r'new frontier model.*December risk update.*\(Model 7\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
