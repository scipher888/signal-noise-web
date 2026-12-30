import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot3-gilbert-author-account', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Anthropic retention terms', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author-reported account and vendor-risk critique')
    p = r'(?:Arlo )?Gilbert[^.!?\n]{0,70}(?:highlighted|reported|wrote|described|cited)[^.!?\n]{0,120}(?:support terms|retention)|according to (?:Arlo )?Gilbert'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify Gilbert as the source interpreting the retention terms.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
