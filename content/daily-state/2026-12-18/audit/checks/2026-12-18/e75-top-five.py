import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-top-five', 'artifact': 'episode', 'type': 'number', 'story': 'EmbeddingGemma', 'quote': 'lifting MedGemma 2 to ninety-five percent accuracy on longitudinal record question answering using only the top five retrieved entries'}


def check(ctx):
    return ctx.require('embeddinggemma', r'On our synthetic longitudinal health-record question-answering benchmark, MedGemma 2 reached 95\.0% accuracy using only the top five records retrieved by EmbeddingGemma for Biomedicine')


if __name__ == '__main__':
    run_cli(CLAIM, check)
