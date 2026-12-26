import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-hosted-providers', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Ling-3.3-flash', 'quote': 'no hosted providers active yet'}


def check(ctx):
    return ctx.require('ling', r'This model isn.t deployed', note='Supports the Hugging Face Inference Providers listing, not an exhaustive search of hosts.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
