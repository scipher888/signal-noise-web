import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e130-random-matrix-analogy', 'artifact': 'episode', 'type': 'comparison', 'story': 'AI math synthesis', 'quote': 'just as random matrices met prime numbers in the nineteen seventies'}


def check(ctx):
    return ctx.need('mtslive', None, 'Verify the historical date and assess whether the analogy is appropriate.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
