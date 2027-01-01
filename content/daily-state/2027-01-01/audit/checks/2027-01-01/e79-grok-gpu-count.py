import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e79-grok-gpu-count', 'artifact': 'episode', 'type': 'number', 'story': 'Grok five', 'quote': 'across two hundred twenty thousand Nvidia GB three hundred GPUs'}


def check(ctx):
    return ctx.require('spacexsi', r'trained on 220,000 NVIDIA GPUs in 11 days', r'We design the model architecture for NVIDIA GB300 NVL72')


if __name__ == '__main__':
    run_cli(CLAIM, check)
