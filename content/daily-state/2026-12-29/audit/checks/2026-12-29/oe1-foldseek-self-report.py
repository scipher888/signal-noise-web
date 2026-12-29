import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe1-foldseek-self-report', 'artifact': 'episode', 'type': 'objection', 'story': 'Foldseek and Claude', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'News report synthesizing Steinegger.s public statements')
    return ctx.ok('framing', q) if ctx.art_has(r'Steinegger.{0,120}\b(?:says|said|reports|reported|told|described)\b') else ctx.fail('framing', q, 'Attribute the access and filter account to Steinegger.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
