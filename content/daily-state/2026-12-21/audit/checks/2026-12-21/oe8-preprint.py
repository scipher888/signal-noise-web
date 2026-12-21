import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe8-preprint', 'artifact': 'episode', 'type': 'objection', 'story': 'Weight-space programming', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Unreviewed arXiv preprint')
    return ctx.ok('framing', q) if ctx.art_has(r'(?is)(?:arXiv|Ding|weight.space|GRPO).{0,110}(?:preprint|unreviewed|not (?:yet )?peer[- ]reviewed)|(?:preprint|unreviewed|not (?:yet )?peer[- ]reviewed).{0,110}(?:arXiv|Ding|weight.space|GRPO)') else ctx.fail('framing', q, 'Identify the WSP study as a preprint or explicitly say it is not peer reviewed.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
