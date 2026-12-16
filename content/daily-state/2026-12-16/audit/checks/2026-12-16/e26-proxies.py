import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-proxies', 'artifact': 'episode', 'type': 'number', 'story': 'Moscow recruitment', 'quote': 'across forty proxies'}


def check(ctx):
    q = ctx.find('russia', r'through at least 40 separate relay servers \(known as proxies\)')
    return ctx.fail('russia', q, '40 is a lower bound, not a confirmed exact count.') if q else ctx.need('russia', None, 'Verify the proxy count and qualifier.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
