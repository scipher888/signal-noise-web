import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-sixteen-bit-rounding', 'artifact': 'episode', 'type': 'number', 'story': 'PocketRL', 'quote': 'trains directly on sixteen-bit weights using half an extra byte per weight to track rounding errors'}


def check(ctx):
    return ctx.require('pocketrl', r'training on 16-bit weights with half an extra byte per weight that carries the rounding error')


if __name__ == '__main__':
    run_cli(CLAIM, check)
