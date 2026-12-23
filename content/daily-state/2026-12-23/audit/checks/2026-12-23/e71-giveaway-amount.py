import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e71-giveaway-amount', 'artifact': 'episode', 'type': 'number', 'story': 'Claude science backlash', 'quote': 'a five-thousand-dollar giveaway'}


def check(ctx):
    return ctx.require('antinuous_', r'giving \$5k in Astra', note='Denominated in Astra credits.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
