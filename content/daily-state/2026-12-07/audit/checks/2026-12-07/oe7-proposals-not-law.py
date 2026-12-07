import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe7-proposals-not-law', 'artifact': 'episode', 'type': 'objection', 'story': 'Frontier AI regulation', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'proposed legislative principles and voluntary Anthropic actions.*not independent audit or enacted law')
    p = ctx.art_has(r'(?i)propos(?:ed|es|ing) (?:five|5|legislative)|not enacted law|not law')
    v = ctx.art_has(r'(?i)\bvoluntar(?:y|ily)\b|unilateral(?:ly)?')
    return ctx.ok('framing', q) if p and v else ctx.fail('framing', q, 'Distinguish the legislative proposals from enacted law and identify the company actions as voluntary.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
