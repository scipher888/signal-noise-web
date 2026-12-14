import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e98-builder-enthusiasts', 'artifact': 'episode', 'type': 'attribution', 'story': 'Astra usage limits', 'quote': 'Enthusiasts say the compute headroom empowers solo builders to create 3D worlds and video pipelines'}


def check(ctx):
    return ctx.require('m4lkxx', r'(?:3x|usage limits|compute headroom).*solo.*3D worlds.*video pipelines')


if __name__ == '__main__':
    run_cli(CLAIM, check)
