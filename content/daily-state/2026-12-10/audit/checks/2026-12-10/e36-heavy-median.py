import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-heavy-median', 'artifact': 'episode', 'type': 'number', 'story': 'Heavy workloads', 'quote': 'the median query uses zero point three three watt-hours'}


def check(ctx):
    return ctx.require('openai', r'Median: 0\.33 watt-hours')


if __name__ == '__main__':
    run_cli(CLAIM, check)
