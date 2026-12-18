import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-retrieval-duplicates', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Benchmark audit', 'quote': 'duplicate retrieval records'}


def check(ctx):
    return ctx.require('gpt63', r'In a code-retrieval task,.*1,856 of the 1,998 documents have an exact duplicate')


if __name__ == '__main__':
    run_cli(CLAIM, check)
