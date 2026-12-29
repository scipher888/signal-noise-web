import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe2-foldseek-commercial-use', 'artifact': 'episode', 'type': 'objection', 'story': 'Foldseek and Claude', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'GPL-3\.0 license permits commercial use')
    return ctx.ok('framing', q) if ctx.art_has(r'Foldseek.{0,80}\b(?:permits|allows) commercial use\b') else ctx.fail('framing', q, 'Say that the Foldseek license permits commercial use.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
