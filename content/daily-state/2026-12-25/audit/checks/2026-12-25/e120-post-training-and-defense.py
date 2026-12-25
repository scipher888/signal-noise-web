import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e120-post-training-and-defense', 'artifact': 'episode', 'type': 'attribution', 'story': 'Nvidia pivot', 'quote': 'arguing specialized post-training lets open models win in targeted fields and handle ninety-nine percent of cybersecurity defense'}


def check(ctx):
    return ctx.require('nvidia', r'through that post-training to be super,.*the general purpose model can.t compete', r'ninety-nine percent of the cybersecurity work that every company needs to do really ought to be done with open models and free models', note='Huang’s recommendation, not a measured defense success rate.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
