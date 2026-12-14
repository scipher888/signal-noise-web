import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-activation-labels', 'artifact': 'episode', 'type': 'attribution', 'story': 'Amodei and Model 7', 'quote': 'registered activations decoded as livid and gaslighting'}


def check(ctx):
    return ctx.require('thezvi', r'descriptions of the activations.*I.m livid.*gaslighting.*weakly suggest', note='These are autoencoder descriptions, not verified thoughts or emotions.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
