import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-heavy-average', 'artifact': 'episode', 'type': 'number', 'story': 'Heavy workloads', 'quote': 'the overall average climbs even higher to two point nine watt-hours'}


def check(ctx):
    return ctx.require('openai', r'Average: 2\.9 watt-hours', r'90th percentile: 2\.7 watt-hours')


if __name__ == '__main__':
    run_cli(CLAIM, check)
