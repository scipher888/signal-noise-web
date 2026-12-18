import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-model-card-reporting', 'artifact': 'episode', 'type': 'qualifier', 'story': 'EmbeddingGemma', 'quote': "all performance metrics are company-reported in Google's model card"}


def check(ctx):
    return ctx.require('embeddinggemma', r'Find full evaluation metrics and protocols in the EmbeddingGemma for Biomedicine model card', note='Refers to the evaluations reported in the announcement, not every possible external metric for the model.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
