import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-gemma4', 'artifact': 'episode', 'type': 'qualifier', 'story': 'EmbeddingGemma', 'quote': 'an open multimodal embedding model built on Gemma 4'}


def check(ctx):
    return ctx.require('embeddinggemma', r'an open, lightweight multimodal embedding model', r'Built on the Gemma 4 architecture', note='Open as described by Google; not a claim of permissive licensing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
