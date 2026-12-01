import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-private-account-count', 'artifact': 'episode', 'type': 'number', 'story': 'Multiplayer AI', 'quote': 'ten thousand private AI accounts'}


def check(ctx):
    return ctx.require('mollick', r'simply has 10,000 private AI accounts')


if __name__ == '__main__':
    run_cli(CLAIM, check)
