import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-uganda', 'artifact': 'episode', 'type': 'attribution', 'story': 'EmbeddingGemma', 'quote': 'frontline tooling built by Crane AI Labs in Uganda'}


def check(ctx):
    return ctx.require('embeddinggemma', r'Crane AI Labs in Uganda, are building with EmbeddingGemma for Biomedicine.*helping frontline health workers', note='Supports ongoing development; not evidence of completed deployment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
