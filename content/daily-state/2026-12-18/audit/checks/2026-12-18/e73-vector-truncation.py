import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e73-vector-truncation', 'artifact': 'episode', 'type': 'qualifier', 'story': 'EmbeddingGemma', 'quote': 'supports shrinking vectors for leaner storage'}


def check(ctx):
    return ctx.require('embeddinggemma', r'truncate embeddings from 768 down to 512 or 256 dimensions, cutting vector index storage')


if __name__ == '__main__':
    run_cli(CLAIM, check)
