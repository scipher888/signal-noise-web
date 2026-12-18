import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe4-mistral-first-party', 'artifact': 'episode', 'type': 'objection', 'story': 'NemoChonks', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported model release blog post')
    return ctx.ok('framing', q) if ctx.art_has(r'(?i)Mistral (?:says|reports|announced)|Mistral.s (?:own|internal|release blog)') else ctx.fail('framing', q, 'Attribute release and vendor claims to Mistral.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
