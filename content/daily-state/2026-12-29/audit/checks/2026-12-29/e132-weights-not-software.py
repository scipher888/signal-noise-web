import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e132-weights-not-software', 'artifact': 'episode', 'type': 'comparison', 'story': 'Open versus closed', 'quote': 'model weights are not ordinary software'}


def check(ctx):
    return ctx.require('snowden', r'Weights are the numbers that a model learns in training', r'He has no problem with open-source software, where people can read the code and spot mistakes', note='Supports the distinction between learned weights and source code in Hinton’s argument.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
