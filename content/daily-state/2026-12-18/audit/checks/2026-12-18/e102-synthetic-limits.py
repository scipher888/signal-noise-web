import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e102-synthetic-limits', 'artifact': 'episode', 'type': 'opinion', 'story': 'EmbeddingGemma', 'quote': 'company benchmarks on synthetic records can only prove so much before real clinicians touch the software'}


def check(ctx):
    return ctx.need('embeddinggemma', ctx.find('embeddinggemma', r'On our synthetic longitudinal health-record question-answering benchmark'), 'The benchmark type is sourced; the limits of generalization and clinical readiness require judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
