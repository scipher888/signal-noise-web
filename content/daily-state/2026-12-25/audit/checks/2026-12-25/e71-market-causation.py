import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e71-market-causation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic notes', 'quote': 'lifting ZEC twenty-two percent and bitcoin seven percent Tuesday before expert review'}


def check(ctx):
    q = ctx.find('anthropic', r'Crypto markets moved before the notes had been read')
    return ctx.fail('anthropic', q, 'Temporal proximity does not establish that the notes lifted prices.') if q else ctx.need('anthropic', None, 'Need evidence of market causation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
