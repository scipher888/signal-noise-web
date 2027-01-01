import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e89-under-half-cost', 'artifact': 'episode', 'type': 'number', 'story': 'Grok five', 'quote': 'under half the per-task cost'}


def check(ctx):
    return ctx.require('semianalysis_', r'less than half the cost: \$51\.28 per task on average at list price, vs\. \$117\.89', note='GDPx average at list prices.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
