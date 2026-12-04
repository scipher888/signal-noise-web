import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e43-peak-error', 'artifact': 'episode', 'type': 'comparison', 'story': 'Crashtral', 'quote': 'twenty-three percent lower on peak deceleration'}


def check(ctx):
    return ctx.require('mistral', r'errors are 14% lower than the best baseline for OLC, 23% lower for peak deceleration')


if __name__ == '__main__':
    run_cli(CLAIM, check)
