import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-overlap', 'artifact': 'episode', 'type': 'comparison', 'story': 'AI math manuscripts', 'quote': 'several of the same conjectures'}


def check(ctx):
    return ctx.require('hn', r'used Claude to obtain results on several of the problems treated here \(family 383 and family 384\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
