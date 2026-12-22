import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-safeguard-rationale', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude release', 'quote': 'Sam McCandlish and safeguards lead Emily Dalton Smith argue the curbs prevent dangerous unguarded models'}


def check(ctx):
    return ctx.require('anthropic22', r'Anthropic cofounder Sam McCandlish framed the decision', r'I don.t want Claude to help build dangerous models without safeguards', r'Emily Dalton Smith, head of product safeguards at Anthropic.{0,320}prevent others from building and releasing models with similar capabilities without corresponding safeguards')


if __name__ == '__main__':
    run_cli(CLAIM, check)
