import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-compressed-size', 'artifact': 'episode', 'type': 'number', 'story': 'EmbeddingGemma', 'quote': 'compresses under two hundred megabytes via LiteRT-LM'}


def check(ctx):
    return ctx.require('embeddinggemma', r'compressed on-device versions starting under 200 MB via LiteRT-LM', note='This is the starting size of on-device versions, not a limit for all configurations.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
