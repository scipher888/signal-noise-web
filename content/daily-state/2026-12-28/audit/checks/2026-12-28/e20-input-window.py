import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-input-window', 'artifact': 'episode', 'type': 'number', 'story': 'Claude Desktop device check', 'quote': 'five-second keyboard and mouse counts'}


def check(ctx):
    return ctx.require('claude', r'counted key presses and mouse events for five seconds, but not which keys')


if __name__ == '__main__':
    run_cli(CLAIM, check)
