import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e57-safdi-position', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude science backlash', 'quote': 'UC Berkeley physicist Ben Safdi'}


def check(ctx):
    return ctx.require('anthropic', r'Ben Safdi is a theoretical particle physics professor at UC Berkeley')


if __name__ == '__main__':
    run_cli(CLAIM, check)
