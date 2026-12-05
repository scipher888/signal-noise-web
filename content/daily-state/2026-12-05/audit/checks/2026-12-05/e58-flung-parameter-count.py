import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-flung-parameter-count', 'artifact': 'episode', 'type': 'number', 'story': 'FLUNG 8B', 'quote': 'At eight billion parameters'}


def check(ctx):
    return ctx.require('bfl', r'train an 8B language flow model that we call FLUNG', note='The architecture table gives 8B excluding embedding and head.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
