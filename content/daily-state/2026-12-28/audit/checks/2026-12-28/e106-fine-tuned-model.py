import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e106-fine-tuned-model', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Riemann eight K and Qwen', 'quote': 'Fine-tuned on it, Qwen3.8-27B'}


def check(ctx):
    return ctx.require('riemann', r'After fine-tuning on Riemann-8K, Qwen3\.8-27B')


if __name__ == '__main__':
    run_cli(CLAIM, check)
