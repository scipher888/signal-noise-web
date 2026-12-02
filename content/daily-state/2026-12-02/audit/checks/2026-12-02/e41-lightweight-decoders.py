import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e41-lightweight-decoders', 'artifact': 'episode', 'type': 'qualifier', 'story': 'CellGemma', 'quote': 'passing those shifts to lightweight decoders'}


def check(ctx):
    return ctx.require('deepmind', r'Lightweight dataset-specific MLP decoders.*map Stage 1 ranked gene outputs and baseline expression into continuous post-perturbation gene expression')


if __name__ == '__main__':
    run_cli(CLAIM, check)
