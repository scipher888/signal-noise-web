import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-quarter-capacity', 'artifact': 'episode', 'type': 'number', 'story': 'Report scope', 'quote': 'covering a little over a quarter of its inference capacity'}


def check(ctx):
    return ctx.require('openai', r'Our data covers just over a quarter of our inference capacity')


if __name__ == '__main__':
    run_cli(CLAIM, check)
