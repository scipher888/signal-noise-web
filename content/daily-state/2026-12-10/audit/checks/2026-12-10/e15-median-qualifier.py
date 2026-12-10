import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-median-qualifier', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Median query', 'quote': 'For a median query'}


def check(ctx):
    return ctx.require('openai', r'Median: 0\.33 watt-hours')


if __name__ == '__main__':
    run_cli(CLAIM, check)
