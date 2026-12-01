import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-uber-internal-data', 'artifact': 'episode', 'type': 'comparison', 'story': 'Shared Skills', 'quote': "Uber's biggest wins came from skills opening internal documents and data"}


def check(ctx):
    return ctx.require('mollick', r'Uber.s biggest wins came from skills that gave agents a way into internal documents and data')


if __name__ == '__main__':
    run_cli(CLAIM, check)
