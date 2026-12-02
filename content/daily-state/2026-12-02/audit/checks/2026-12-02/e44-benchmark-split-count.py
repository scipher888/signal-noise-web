import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-benchmark-split-count', 'artifact': 'episode', 'type': 'number', 'story': 'CellGemma', 'quote': 'all thirty-two benchmark splits on ten datasets'}


def check(ctx):
    return ctx.require('deepmind', r'validated across 10 perturbation benchmarks spanning 32 held-out generalization splits', r'fine-tuned on 10 public perturbation datasets')


if __name__ == '__main__':
    run_cli(CLAIM, check)
