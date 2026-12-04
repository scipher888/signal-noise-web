import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-mesh-compression', 'artifact': 'episode', 'type': 'number', 'story': 'Crashtral', 'quote': 'compresses a mesh of more than twenty million nodes into a few thousand tokens'}


def check(ctx):
    s = ctx.find('mistral', r'over 20 million nodes.*(?:few|several) thousand tokens|(?:few|several) thousand tokens.*over 20 million nodes')
    if s:
        return ctx.ok('mistral', s)
    q = ctx.find('mistral', r'reducing a vehicle mesh of millions of nodes to a few thousand tokens')
    return ctx.fail('mistral', q, 'The token-count statement does not specify meshes over 20 million nodes; that figure describes supported mesh scale separately.') if q else ctx.need('mistral', None, 'Verify both figures for the same mesh.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
