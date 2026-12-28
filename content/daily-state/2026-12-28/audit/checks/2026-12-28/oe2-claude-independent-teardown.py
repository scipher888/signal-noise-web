import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe2-claude-independent-teardown', 'artifact': 'episode', 'type': 'objection', 'story': 'Claude Desktop device check', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'with LiteLoaderCC and Sulat client-binary teardowns')
    if not ctx.art_has(r'LiteLoaderCC[^\n]{0,150}(?:teardown|report|researchers|live capture)|(?:reverse engineers|teardown)[^\n]{0,120}LiteLoaderCC'):
        return ctx.fail('framing', q, 'Distinguish external teardown findings from the company’s account.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
