import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-olc-error', 'artifact': 'episode', 'type': 'comparison', 'story': 'Crashtral', 'quote': 'fourteen percent lower error on Occupant Load Criterion'}


def check(ctx):
    return ctx.require('mistral', r'Occupant Load Criterion \(OLC\): the constant deceleration', r'errors are 14% lower than the best baseline for OLC')


if __name__ == '__main__':
    run_cli(CLAIM, check)
