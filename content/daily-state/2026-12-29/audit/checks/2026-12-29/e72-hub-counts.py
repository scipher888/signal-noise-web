import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-hub-counts', 'artifact': 'episode', 'type': 'attribution', 'story': 'Nvidia model hub', 'quote': 'it documents over one thousand one hundred models and nearly four hundred datasets'}


def check(ctx):
    return ctx.require('nvidia', r'\bmodels 1,138\b', r'\bdatasets 394\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)
