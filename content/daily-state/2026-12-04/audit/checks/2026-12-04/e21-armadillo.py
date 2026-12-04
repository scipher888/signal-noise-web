import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-armadillo', 'artifact': 'episode', 'type': 'attribution', 'story': 'Crashtral', 'quote': 'Built on an architecture Mistral calls Armadillo'}


def check(ctx):
    return ctx.require('mistral', r'We benchmarked the Armadillo architecture, on which Crashtral is based')


if __name__ == '__main__':
    run_cli(CLAIM, check)
