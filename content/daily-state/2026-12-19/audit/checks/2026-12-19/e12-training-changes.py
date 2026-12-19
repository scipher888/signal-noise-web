import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-training-changes', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic pretraining restrictions', 'quote': 'Anthropic also disclosed that since releasing Claude Fable 5.2 in November, it baked training changes into public models to slow gains on pretraining, architectures, and GPU kernels'}


def check(ctx):
    return ctx.require('anthropic', r'Since launching Claude Fable 5\.2.*how we train publicly released models', r'limiting how much each new model improves at developing pretraining methods, AI architectures, and kernels', r'kernels.*GPU code', r'launch of Fable 5\.2 in November')


if __name__ == '__main__':
    run_cli(CLAIM, check)
