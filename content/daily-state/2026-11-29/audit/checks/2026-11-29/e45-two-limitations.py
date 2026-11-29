import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-two-limitations', 'artifact': 'episode', 'type': 'number', 'story': 'AISI monitor study', 'quote': 'it exposes two structural flaws in simulated safety testing'}


def check(ctx):
    return ctx.require('uk2', r'The choice of attack policy has a strong effect on monitor evaluation results', r'synthetic transcripts that are only a proxy for what real harmful agent activity would look like in deployment', note='Two distinct limitations: sensitivity to policy choice and uncertain representativeness.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
