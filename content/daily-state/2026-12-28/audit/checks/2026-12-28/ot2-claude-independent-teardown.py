import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot2-claude-independent-teardown', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Claude Desktop device check', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'with LiteLoaderCC and Sulat client-binary teardowns')
    if not ctx.art_has(r'LiteLoaderCC[^\n]{0,120}(?:teardown|report|live capture)|(?:teardown|researchers)[^\n]{0,100}LiteLoaderCC'):
        return ctx.fail('framing', q, 'Identify the external teardown or capture as distinct from the company confirmation.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
