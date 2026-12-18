import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot3-preprint', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Anthropic conjecture catalog', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Preprint landing page for Anthropic.s technical paper; experimental support is company-reported and awaiting independent peer review')
    return ctx.ok('framing', q) if ctx.art_has(r'(?i)preprint|not (?:yet )?peer[- ]reviewed|awaiting independent peer review') else ctx.fail('framing', q, 'Disclose the preprint or pending peer review when describing Anthropic’s experimental evidence.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
