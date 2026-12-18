import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-offline-design', 'artifact': 'episode', 'type': 'qualifier', 'story': 'EmbeddingGemma', 'quote': 'Designed for local workstations and offline clinics'}


def check(ctx):
    return ctx.require('embeddinggemma', r'We designed EmbeddingGemma for Biomedicine.*running on local workstations, hospital servers, or completely offline')


if __name__ == '__main__':
    run_cli(CLAIM, check)
