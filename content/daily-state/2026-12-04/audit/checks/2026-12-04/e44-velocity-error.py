import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-velocity-error', 'artifact': 'episode', 'type': 'comparison', 'story': 'Crashtral', 'quote': 'nineteen percent lower on velocity change'}


def check(ctx):
    return ctx.require('mistral', r'Velocity change \(ΔV\): how much', r'errors are .*19% lower for ΔV')


if __name__ == '__main__':
    run_cli(CLAIM, check)
