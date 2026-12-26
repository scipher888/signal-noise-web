import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe5-zvi-secondary-source', 'artifact': 'episode', 'type': 'objection', 'story': 'METR control report', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Independent synthesis and commentary on METR.s embedded control assessment')
    if not q:
        return ctx.need('framing', None, 'Find commentary provenance.')
    return ctx.ok('framing', q) if ctx.art_has(r'Mowshowitz.{0,100}(?:breakdown|commentary|analysis|highlighted)|(?:breakdown|commentary|analysis).{0,100}Mowshowitz') else ctx.fail('framing', q, 'Distinguish Mowshowitz’s commentary from METR’s primary assessment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
