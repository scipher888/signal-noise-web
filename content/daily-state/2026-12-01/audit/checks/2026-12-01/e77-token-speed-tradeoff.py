import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-token-speed-tradeoff', 'artifact': 'episode', 'type': 'comparison', 'story': 'Truss', 'quote': 'trading extra tokens upfront so downstream compilers check proofs an order of magnitude faster'}


def check(ctx):
    q = ctx.find('btaylor', r'a simple validation process that can be an order of magnitude faster than constructing the proof itself')
    if q:
        return ctx.fail('btaylor', q, 'The author describes a possible validation speedup relative to constructing the proof, not a guaranteed downstream factor.')
    return ctx.need('btaylor', None, 'Verify the claimed speedup, modality, and baseline.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
