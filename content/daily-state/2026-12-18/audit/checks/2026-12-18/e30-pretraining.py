import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e30-pretraining', 'artifact': 'episode', 'type': 'attribution', 'story': 'NemoChonks', 'quote': 'jointly pretrained with NVIDIA through the Nemotron Coalition'}


def check(ctx):
    return ctx.require('mistralai', r'NemoChonks are jointly pretrained with @NVIDIAAI\s+as part of the Nemotron Coalition')


if __name__ == '__main__':
    run_cli(CLAIM, check)
