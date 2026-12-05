import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-disclosures', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic disclosures', 'quote': 'Anthropic just published its pretraining loss curves and an aggregate compute disclosure'}


def check(ctx):
    return ctx.require('framing', r'Anthropic publishes pretraining loss, ECI trends, and sub-1e26 FLOP compute disclosures')


if __name__ == '__main__':
    run_cli(CLAIM, check)
