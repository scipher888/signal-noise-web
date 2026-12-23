import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-startup', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude science backlash', 'quote': 'commercial startup Antinuous'}


def check(ctx):
    return ctx.require('antinuous_', r'Commercial startup explicitly partnering')


if __name__ == '__main__':
    run_cli(CLAIM, check)
