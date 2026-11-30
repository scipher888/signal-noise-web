import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-web-runtime', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Selune', 'quote': 'Jenevelle, a pure MoonBit browser runtime'}


def check(ctx):
    return ctx.require('selune', r'Jenevelle v1 \+ v2 — Pure-MoonBit Web Runtime')


if __name__ == '__main__':
    run_cli(CLAIM, check)
