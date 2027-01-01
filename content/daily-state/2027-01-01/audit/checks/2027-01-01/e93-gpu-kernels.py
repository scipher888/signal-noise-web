import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e93-gpu-kernels', 'artifact': 'episode', 'type': 'comparison', 'story': 'Grok five', 'quote': 'Grok five beat Astra on GPU kernels'}


def check(ctx):
    return ctx.require('spacexsi2', r'Grok beat Astra by 36 points on GPU kernels')


if __name__ == '__main__':
    run_cli(CLAIM, check)
