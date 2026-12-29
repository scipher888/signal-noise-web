import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e115-mobile-overbreadth', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Umber Finch', 'quote': 'mobile apps carried overbroad inspection code'}


def check(ctx):
    q = ctx.find('anthropic', r'Our iOS and Android apps also included code related to a similar test')
    return ctx.fail('anthropic', q, 'Similar mobile test code is not evidence that the mobile code was broader than required.') if q else ctx.need('anthropic', None, 'Need evidence specific to the mobile implementation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
