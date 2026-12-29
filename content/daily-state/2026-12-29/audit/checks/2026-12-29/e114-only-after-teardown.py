import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e114-only-after-teardown', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Umber Finch', 'quote': 'revealing only after a public teardown that mobile apps carried overbroad inspection code'}


def check(ctx):
    q = ctx.find('anthropic', r'Our iOS and Android apps also included code related to a similar test')
    return ctx.fail('anthropic', q, 'Similar mobile code is disclosed; the vendor does not extend the breadth admission to mobile, and this does not establish first-disclosure timing.') if q else ctx.need('anthropic', None, 'Need mobile-specific evidence and a disclosure timeline.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
