import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-six-week-minimum', 'artifact': 'episode', 'type': 'number', 'story': 'Frontier AI regulation', 'quote': 'at least six weeks'}


def check(ctx):
    return ctx.require('anthropic', r'delayed the pretraining of our next model by at least six weeks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
