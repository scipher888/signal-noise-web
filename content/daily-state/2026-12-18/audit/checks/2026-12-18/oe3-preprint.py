import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe3-preprint', 'artifact': 'episode', 'type': 'objection', 'story': 'Claude Conjectures', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Preprint landing page for Anthropic.s technical paper; experimental support is company-reported and awaiting independent peer review')
    return ctx.ok('framing', q) if ctx.art_has(r'(?i)Anthropic[^.!?]*(?:preprint|not (?:yet )?peer[- ]reviewed)|(?:preprint|awaiting independent peer review)[^.!?]*(?:Anthropic|conjectures)') else ctx.fail('framing', q, 'Identify the experimental report as a preprint or explicitly say that independent peer review is pending.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
