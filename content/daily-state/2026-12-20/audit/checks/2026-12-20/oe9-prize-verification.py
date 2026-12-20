import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe9-prize-verification', 'artifact': 'episode', 'type': 'objection', 'story': 'BSD preprint', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'full Clay-level verification is established')
    if not ctx.art_has(r'not a solved prize|(?:Clay|full prize)[^.!?]{0,55}(?:not established|not verified|unverified)|(?:no|without) full Clay[- ]level verification'):
        return ctx.fail('framing', q, 'State that verification of the full prize problem is not established.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
