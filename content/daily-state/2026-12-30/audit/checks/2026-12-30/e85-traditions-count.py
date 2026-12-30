import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e85-traditions-count', 'artifact': 'episode', 'type': 'number', 'story': 'Claude constitution', 'quote': 'over fifteen religious and cross-cultural traditions'}


def check(ctx):
    return ctx.require('claude22', r'wisdom traditions.*from more than 15 religious and cross-cultural groups', note='The source counts groups in the wisdom-traditions discussions.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
