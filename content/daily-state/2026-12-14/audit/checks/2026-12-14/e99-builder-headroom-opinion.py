import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e99-builder-headroom-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Astra usage limits', 'quote': 'the compute headroom empowers solo builders to create 3D worlds and video pipelines'}


def check(ctx):
    return ctx.need(None, None, 'Causal judgment about builder productivity.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
