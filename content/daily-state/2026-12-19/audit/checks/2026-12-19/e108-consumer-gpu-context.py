import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e108-consumer-gpu-context', 'artifact': 'episode', 'type': 'number', 'story': 'Muse Glimmer 1.5', 'quote': 'Fitting a thirty-billion-parameter Apache model with a million-token window onto a single consumer GPU'}


def check(ctx):
    return ctx.support_or_contradict('michaelgannotti', r'full million tokens.*entirely on a single consumer GPU', r'On a 24 GiB GPU, that means 512K context out of the box or a full million tokens if you offload the vision encoder to CPU', 'The cited consumer GPU setup requires CPU offload for the full window; weights-plus-cache footprint is not the full deployment footprint.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
