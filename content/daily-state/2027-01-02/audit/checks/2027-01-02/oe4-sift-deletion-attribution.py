import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe4-sift-deletion-attribution', 'artifact': 'episode', 'type': 'objection', 'story': 'Closed AI harnesses', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'deletion work and non-training assurances are company-reported')
    return ctx.ok('framing', q) if ctx.art_has(r'Anthropic (?:says|said|reports).{0,90}working with Sift to delete') else ctx.fail('framing', q, 'Present deletion as company-reported work in progress.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
