import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-offline-throughput', 'artifact': 'episode', 'type': 'comparison', 'story': 'Cohere Transcribe', 'quote': 'offline throughput topping eight thousand seven hundred times real time on H200 hardware'}


def check(ctx):
    return ctx.require('cohere', r'Batch-offline throughput', r'Transcribe 2 maintains the lowest English WER and runs at over 8,700× real time', r'Results measured on NVIDIA H200 GPUs')


if __name__ == '__main__':
    run_cli(CLAIM, check)
