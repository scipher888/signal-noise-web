import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-tv-minutes', 'artifact': 'episode', 'type': 'comparison', 'story': 'Heavy workloads', 'quote': 'a bit over two minutes of television'}


def check(ctx):
    return ctx.require('openai', r'Average: 2\.9 watt-hours, a little over two minutes of TV')


if __name__ == '__main__':
    run_cli(CLAIM, check)
