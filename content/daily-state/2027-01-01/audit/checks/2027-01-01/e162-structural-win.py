import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e162-structural-win', 'artifact': 'episode', 'type': 'opinion', 'story': 'River one', 'quote': 'the open ecosystem clearly takes the structural win'}


def check(ctx):
    return ctx.need(None, None, 'Editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
