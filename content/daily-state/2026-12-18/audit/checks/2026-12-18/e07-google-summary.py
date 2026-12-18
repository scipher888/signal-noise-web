import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-google-summary', 'artifact': 'episode', 'type': 'attribution', 'story': 'EmbeddingGemma', 'quote': 'Google DeepMind launching an open biomedical embedding model for offline clinical search'}


def check(ctx):
    return ctx.require('embeddinggemma', r'Research Product Manager, Google DeepMind', r'releasing EmbeddingGemma for Biomedicine, an open, lightweight multimodal embedding model', r'unifies medical images, clinical text, and single-cell data to power private, offline search')


if __name__ == '__main__':
    run_cli(CLAIM, check)
