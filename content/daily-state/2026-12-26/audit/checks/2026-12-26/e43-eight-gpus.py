import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e43-eight-gpus', 'artifact': 'episode', 'type': 'number', 'story': 'Ling-3.3-flash', 'quote': 'eight H200 or B200 GPUs'}


def check(ctx):
    return ctx.require('ling', r'Standard serving.*8× 141GB-class GPUs \(H200 / B200\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
