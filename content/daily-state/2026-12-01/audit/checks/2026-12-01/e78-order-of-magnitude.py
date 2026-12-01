import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e78-order-of-magnitude', 'artifact': 'episode', 'type': 'number', 'story': 'Truss', 'quote': 'check proofs an order of magnitude faster'}


def check(ctx):
    q = ctx.find('btaylor', r'a simple validation process that can be an order of magnitude faster than constructing the proof itself')
    if q:
        return ctx.fail('btaylor', q, 'The magnitude appears, but the claim omits both can be and the proof-construction baseline.')
    return ctx.need('btaylor', None, 'Locate the source’s numerical comparison.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
