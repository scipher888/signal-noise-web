import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-breakthrough', 'artifact': 'episode', 'type': 'opinion', 'story': 'Crashtral', 'quote': 'The breakthrough lies in how Crashtral reads a car.'}


def check(ctx):
    return ctx.need(None, None, 'Editorial assessment of novelty.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
