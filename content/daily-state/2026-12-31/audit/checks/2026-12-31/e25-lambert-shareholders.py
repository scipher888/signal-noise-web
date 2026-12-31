import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-lambert-shareholders', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok distillation', 'quote': "Electrek's Fred Lambert argues Tesla shareholders took the hit"}


def check(ctx):
    return ctx.require('spacex', r'Fred Lambert \| Dec 30 2026', r'Tesla shareholders are getting the downside of it anyway')


if __name__ == '__main__':
    run_cli(CLAIM, check)
