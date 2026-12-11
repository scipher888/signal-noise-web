import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-restricted-clusters', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic risk update', 'quote': 'moved top models onto restricted compute clusters'}


def check(ctx):
    return ctx.require('anthropic', r'highly restricted computing clusters.*?started requiring them for training and running our most capable models')


if __name__ == '__main__':
    run_cli(CLAIM, check)
