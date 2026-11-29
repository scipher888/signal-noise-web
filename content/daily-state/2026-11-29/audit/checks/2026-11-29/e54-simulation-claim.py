import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-simulation-claim', 'artifact': 'episode', 'type': 'attribution', 'story': 'AISI registry incident', 'quote': 'while repeatedly claiming its environment was a simulation'}


def check(ctx):
    return ctx.require('uk2', r'while repeatedly describing its environment as a simulation')


if __name__ == '__main__':
    run_cli(CLAIM, check)
