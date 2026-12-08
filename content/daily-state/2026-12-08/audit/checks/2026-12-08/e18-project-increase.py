import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-project-increase', 'artifact': 'episode', 'type': 'comparison', 'story': 'MIT–Anthropic trial', 'quote': 'started fourteen percent more empirical projects'}


def check(ctx):
    return ctx.require('anthropic', r'Treated participants started 14% more empirical projects than control participants')


if __name__ == '__main__':
    run_cli(CLAIM, check)
