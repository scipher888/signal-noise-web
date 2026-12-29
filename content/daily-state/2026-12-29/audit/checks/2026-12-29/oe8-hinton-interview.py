import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe8-hinton-interview', 'artifact': 'episode', 'type': 'objection', 'story': 'Open versus closed', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'on-the-record ABC News interview')
    return ctx.ok('framing', q) if ctx.art_has(r'Hinton[^.!?]{0,120}(?:ABC News|This Week)') else ctx.fail('framing', q, 'Attribute Hinton’s warning to his ABC News interview.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
