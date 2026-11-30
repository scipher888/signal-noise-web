import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-companions', 'artifact': 'episode', 'type': 'attribution', 'story': 'Selune', 'quote': 'Hoskinson also shipped Jenevelle, a pure MoonBit browser runtime, and SeluneCraft'}


def check(ctx):
    return ctx.require('selune', r'CharlesHoskinson/selune', r'Jenevelle v1 \+ v2 — Pure-MoonBit Web Runtime', r'SelûneCraft v2 on Jenevelle')


if __name__ == '__main__':
    run_cli(CLAIM, check)
