import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e71-nonzero-sum', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI household spending', 'quote': 'Andreessen Horowitz highlights accelerating penetration in middle- and lower-income tiers plus ten point four percent multi-subscription overlap as early non-zero-sum growth'}


def check(ctx):
    q = ctx.find('a16z', r'consumer AI is looking less and less like a zero-sum competition')
    return ctx.fail('a16z', q, 'The non-zero-sum interpretation is attached to multi-vendor adoption; income-tier growth is discussed separately.') if q else ctx.need('a16z', None, 'Check which evidence the newsletter links to its non-zero-sum interpretation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
