import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-suleyman', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude Constitution', 'quote': "Mustafa Suleyman's warning against treating software as sentient"}


def check(ctx):
    q = ctx.find('anthropic22222', r'A subordinate and aligned AI whose only purpose is to serve humanity, built explicitly as a system without sentience or moral patienthood')
    if q and ctx.find('anthropic22222', r'Mustafa Suleyman, A warning about .model welfare'):
        return ctx.ok('anthropic22222', q, 'Supports Suleyman’s attributed warning in the context of AI model welfare, not a claim about all software.')
    return ctx.need('anthropic22222', q, 'Verify the attribution and scope.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
