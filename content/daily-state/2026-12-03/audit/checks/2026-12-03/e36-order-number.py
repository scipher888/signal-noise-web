import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-order-number', 'artifact': 'episode', 'type': 'number', 'story': 'Federal statement', 'quote': "June's Executive Order 14412"}


def check(ctx):
    q = ctx.find('pqc', r'In \w+, President Trump signed Executive Order \d+')
    if not q:
        return ctx.need('pqc', None, 'No signing month and order number found.')
    return ctx.ok('pqc', q) if re.search(r'In June, President Trump signed Executive Order 14412\b', q, re.I) else ctx.fail('pqc', q, 'Signing month or order number differs.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
