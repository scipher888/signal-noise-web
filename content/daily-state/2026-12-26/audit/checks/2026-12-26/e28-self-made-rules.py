import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-self-made-rules', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude protein data', 'quote': 'advises clearing self-made rules'}


def check(ctx):
    return ctx.require('opus2', r'Douglas recommends regularly clearing out the rules the model creates for itself')


if __name__ == '__main__':
    run_cli(CLAIM, check)
