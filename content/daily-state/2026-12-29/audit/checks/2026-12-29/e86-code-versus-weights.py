import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e86-code-versus-weights', 'artifact': 'episode', 'type': 'comparison', 'story': 'Open versus closed', 'quote': 'Hinton distinguished open-source code from weights'}


def check(ctx):
    return ctx.require('snowden', r'The ban he described would cover newer, more powerful models', r'He has no problem with open-source software, where people can read the code and spot mistakes')


if __name__ == '__main__':
    run_cli(CLAIM, check)
