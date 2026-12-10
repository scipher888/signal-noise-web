import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-heavy-p90', 'artifact': 'episode', 'type': 'number', 'story': 'Heavy workloads', 'quote': 'the ninetieth percentile jumps to two point seven watt-hours'}


def check(ctx):
    return ctx.require('openai', r'90th percentile: 2\.7 watt-hours')


if __name__ == '__main__':
    run_cli(CLAIM, check)
