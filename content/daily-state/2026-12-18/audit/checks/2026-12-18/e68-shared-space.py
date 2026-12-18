import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-shared-space', 'artifact': 'episode', 'type': 'qualifier', 'story': 'EmbeddingGemma', 'quote': 'maps clinical text, medical images, and single-cell gene data into one shared space'}


def check(ctx):
    return ctx.require('embeddinggemma', r'mapping medical images, clinical text, and single-cell gene expression profiles into a shared embedding space')


if __name__ == '__main__':
    run_cli(CLAIM, check)
