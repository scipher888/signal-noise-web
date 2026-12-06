import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e02-debate-topics', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Overview', 'quote': 'one about rogue AI agents buying their own servers and another about whether Washington can lock Beijing out of advanced chips'}


def check(ctx):
    q = ctx.find('mustafasuleyman', r'use their profits to buy their own compute')
    if q and ctx.absent('mustafasuleyman', r'buy their own servers'):
        return ctx.fail('mustafasuleyman', q, 'Buying compute does not necessarily mean buying physical servers.')
    return ctx.need('framing', None, 'Verify both topics and the distinction between acquiring compute and owning hardware.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
