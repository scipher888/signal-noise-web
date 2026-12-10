import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-tv-seconds', 'artifact': 'episode', 'type': 'comparison', 'story': 'Median query', 'quote': 'about what a television uses in fifteen seconds'}


def check(ctx):
    return ctx.require('openai', r'Median: 0\.33 watt-hours, about as much as a TV uses in 15 seconds')


if __name__ == '__main__':
    run_cli(CLAIM, check)
