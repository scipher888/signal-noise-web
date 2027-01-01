import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-server-training-opt-out', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI telemetry', 'quote': 'confirmed training opt-outs held server-side'}


def check(ctx):
    return ctx.require('spacexsi2', r'OpenAI confirmed training opt-outs were still enforced server-side', note='Company confirmation as reported by Latent Space, not verified by the captures.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
