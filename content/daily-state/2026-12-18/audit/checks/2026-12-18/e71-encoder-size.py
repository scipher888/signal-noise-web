import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e71-encoder-size', 'artifact': 'episode', 'type': 'number', 'story': 'EmbeddingGemma', 'quote': 'uses two hundred seventy million parameters for text or four hundred forty million for text and images'}


def check(ctx):
    return ctx.require('embeddinggemma', r'270 million parameters for text only, or 440 million for text and images')


if __name__ == '__main__':
    run_cli(CLAIM, check)
