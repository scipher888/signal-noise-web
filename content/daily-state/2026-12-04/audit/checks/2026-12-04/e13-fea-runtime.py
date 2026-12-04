import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e13-fea-runtime', 'artifact': 'episode', 'type': 'number', 'story': 'Crashtral', 'quote': 'Normally, simulating a full-vehicle frontal crash with finite element analysis takes hours across hundreds of processor cores'}


def check(ctx):
    return ctx.require('mistral', r'finite element analysis \(FEA\) simulations', r'Each full-vehicle run takes hours on hundreds or thousands of CPU cores', r'Full-vehicle frontal impact')


if __name__ == '__main__':
    run_cli(CLAIM, check)
