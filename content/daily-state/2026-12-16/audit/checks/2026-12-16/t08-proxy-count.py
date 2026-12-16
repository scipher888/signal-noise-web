import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-proxy-count', 'artifact': 'takeaways', 'type': 'number', 'story': 'Moscow recruitment network', 'quote': 'across forty proxies'}


def check(ctx):
    q = ctx.find('russia', r'through at least 40 separate relay servers \(known as proxies\)')
    return ctx.fail('russia', q, '40 is a minimum, not a confirmed exact count.') if q else ctx.need('russia', None, 'Verify the proxy count.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
