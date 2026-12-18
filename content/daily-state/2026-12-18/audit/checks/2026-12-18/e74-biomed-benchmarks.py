import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e74-biomed-benchmarks', 'artifact': 'episode', 'type': 'attribution', 'story': 'EmbeddingGemma', 'quote': 'DeepMind reports beating baselines on thirty-two of thirty-three biomedical benchmarks'}


def check(ctx):
    return ctx.require('embeddinggemma', r'Google DeepMind', r'outperforms baselines on 32 of 33 primary biomedical benchmarks in the model card', note='The denominator is the primary benchmarks in the company model card.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
