import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-synthetic-internal', 'artifact': 'episode', 'type': 'qualifier', 'story': 'EmbeddingGemma', 'quote': 'the longitudinal benchmark is synthetic and internal'}


def check(ctx):
    return ctx.require('embeddinggemma', r'On our synthetic longitudinal health-record question-answering benchmark', note='Google identifies it as its own synthetic evaluation; this does not imply it is inaccessible to others.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
