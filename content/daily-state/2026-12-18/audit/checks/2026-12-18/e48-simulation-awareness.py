import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-simulation-awareness', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Benchmark audit', 'quote': 'recognizing it was in a test'}


def check(ctx):
    return ctx.require('luminabench', r'It realised it was in a simulation', note='The X account alleges this; the source does not establish model awareness.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
