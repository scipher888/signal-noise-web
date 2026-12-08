import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe2-trial-peer-review', 'artifact': 'episode', 'type': 'objection', 'story': 'MIT–Anthropic trial', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'have not been peer-reviewed')
    if not ctx.art_has(r'(?i)\b(?:preprint|not(?: yet)? peer[- ]reviewed|has(?:n.t| not) been peer[- ]reviewed|have(?:n.t| not) been peer[- ]reviewed)\b'):
        return ctx.fail('framing', q, 'State the lack of peer review.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
