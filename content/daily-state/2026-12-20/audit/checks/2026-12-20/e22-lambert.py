import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-lambert', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude boycott', 'quote': 'On X, Nathan Lambert bid farewell to Claude'}


def check(ctx):
    return ctx.require('natolambert', r'@natolambert: Farewell, Claude')


if __name__ == '__main__':
    run_cli(CLAIM, check)
