import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe2-parliament-document-limit', 'artifact': 'episode', 'type': 'objection', 'story': 'Anthropic audit', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'underlying Parliament PDF was not directly parsed')
    has = ctx.art_has(r'(?is)(?:(?:letter|Parliament.{0,20}(?:PDF|document)).{0,50}(?:not|never).{0,25}(?:parsed|reviewed|verified|examined)|(?:not|didn.t|haven.t).{0,35}(?:parse|review|verify|examine|read).{0,45}(?:letter|Parliament.{0,20}(?:PDF|document)))')
    return ctx.ok('framing', q) if has else ctx.fail('framing', q, 'Disclose that the underlying parliamentary document was not directly reviewed.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
