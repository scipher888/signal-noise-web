import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-finer-mesh-data', 'artifact': 'episode', 'type': 'comparison', 'story': 'Crashtral', 'quote': 'needs eighteen times fewer simulations than training from scratch on a mesh five times finer'}


def check(ctx):
    return ctx.require('mistral', r'On a mesh five times finer than the finest vehicle mesh in the pre-training corpus, Crashtral reaches benchmark displacement accuracy with 18 times fewer simulations than training from scratch')


if __name__ == '__main__':
    run_cli(CLAIM, check)
