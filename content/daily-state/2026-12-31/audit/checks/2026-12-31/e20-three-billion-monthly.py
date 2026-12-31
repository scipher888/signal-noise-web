import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-three-billion-monthly', 'artifact': 'episode', 'type': 'number', 'story': 'Grok distillation', 'quote': 'three billion dollars monthly for compute'}


def check(ctx):
    return ctx.require('spacex', r'expects to pay it \$3 billion a month to rent computing power')


if __name__ == '__main__':
    run_cli(CLAIM, check)
