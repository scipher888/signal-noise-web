import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-tactical-leverage', 'artifact': 'episode', 'type': 'comparison', 'story': 'Shared Skills', 'quote': 'as models improve, detailed tactical recipes lose leverage'}


def check(ctx):
    return ctx.require('mollick', r'as models get better, skills start to have less influence over the AI', r'Over time, organizations may need fewer tactical recipes explaining how to do a task')


if __name__ == '__main__':
    run_cli(CLAIM, check)
