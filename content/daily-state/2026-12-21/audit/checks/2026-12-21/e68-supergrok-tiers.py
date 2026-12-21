import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-supergrok-tiers', 'artifact': 'episode', 'type': 'comparison', 'story': 'AI household spending', 'quote': 'after launching pricier SuperGrok tiers'}


def check(ctx):
    return ctx.require('a16z', r'For Grok, the big July jump in monthly payments aligns with the rollout of the higher priced SuperGrok Plus and Heavy tiers', note='The source reports an alignment in timing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
