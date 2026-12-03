import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e84-vercel-upgrade', 'artifact': 'episode', 'type': 'comparison', 'story': 'Runtime compatibility', 'quote': 'Node 22 on Vercel needs an upgrade to Node 24'}


def check(ctx):
    return ctx.require('pqc2', r'Vercel.s Node 22 didn.t.*silently fell back to classical X25519', r'Bumped Vercel to Node 24\.x', note='Upgrade is for hybrid negotiation in the documented stack.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
