import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-self-funded', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude boycott', 'quote': 'a self-funded campaign called Dump Claude'}


def check(ctx):
    return ctx.require('mitnc2', r'Independent and self-funded', r'Dump Claude', note='The campaign describes itself as self-funded.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
