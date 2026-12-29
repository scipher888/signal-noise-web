import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe6-nvidia-unverified', 'artifact': 'episode', 'type': 'objection', 'story': 'Nvidia rumor', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'verification_status: unverified_debate')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:unverified|unconfirmed)[^.!?]{0,70}(?:Nvidia|rumor)|Nvidia[^.!?]{0,70}(?:unverified|unconfirmed)') else ctx.fail('framing', q, 'Explicitly label the Nvidia model rumor unverified.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
