import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e85-budget-per-model', 'artifact': 'episode', 'type': 'number', 'story': 'Ramp audit', 'quote': 'each model one thousand dollars'}


def check(ctx):
    return ctx.require('ramp', r'We gave three models \$1,000 each')


if __name__ == '__main__':
    run_cli(CLAIM, check)
