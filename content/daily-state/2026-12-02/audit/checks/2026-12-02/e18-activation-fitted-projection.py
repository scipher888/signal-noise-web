import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-activation-fitted-projection', 'artifact': 'episode', 'type': 'comparison', 'story': 'PocketRL', 'quote': "instead of random gradient compression, PocketRL projects each layer's gradients and optimizer state onto a small basis fitted to its input activations"}


def check(ctx):
    return ctx.require('pocketrl', r"project each layer's gradient and optimizer state onto a small basis fitted to the layer's input activations.*random projections used in prior work")


if __name__ == '__main__':
    run_cli(CLAIM, check)
