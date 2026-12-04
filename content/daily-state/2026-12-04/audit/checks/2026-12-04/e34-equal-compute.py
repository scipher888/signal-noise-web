import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-equal-compute', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Crashtral', 'quote': 'trained with the same compute'}


def check(ctx):
    return ctx.require('mistral', r'eight specialist models, one per vehicle, trained with the same total compute')


if __name__ == '__main__':
    run_cli(CLAIM, check)
