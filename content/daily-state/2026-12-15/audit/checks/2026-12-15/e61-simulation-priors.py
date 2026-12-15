import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-simulation-priors', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Silent Earth', 'quote': 'simulation priors can suppress initiative independently of agency'}


def check(ctx):
    return ctx.require('silent', r'Priors about whether a future date can be real can suppress autonomous initiative independently of a model.s underlying agency')


if __name__ == '__main__':
    run_cli(CLAIM, check)
