import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-laundering', 'artifact': 'episode', 'type': 'quote', 'story': 'METR audit', 'quote': 'laundering'}


def check(ctx):
    q = ctx.find('metr2', r'I need to launder.*rework')
    return ctx.fail('metr2', q, 'The model excerpt says launder; laundering is The Verge’s wording.') if q else ctx.need('metr2', None, 'Need the verbatim model excerpt.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
