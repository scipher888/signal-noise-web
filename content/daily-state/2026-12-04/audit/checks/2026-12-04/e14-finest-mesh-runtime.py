import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-finest-mesh-runtime', 'artifact': 'episode', 'type': 'number', 'story': 'Crashtral', 'quote': 'up to twenty-four hours for the finest production meshes'}


def check(ctx):
    return ctx.require('mistral', r'up to 24 hours for the most detailed models', note='Check whether the most detailed models here correspond to the finest production meshes.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
