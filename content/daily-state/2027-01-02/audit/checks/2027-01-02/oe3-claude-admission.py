import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe3-claude-admission', 'artifact': 'episode', 'type': 'objection', 'story': 'Closed AI harnesses', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company admission reported by The Verge')
    return ctx.ok('framing', q) if ctx.art_has(r'Anthropic.{0,55}(?:admitted|admitting|acknowledged|said).{0,120}(?:titles|Sift)') else ctx.fail('framing', q, 'Attribute the title-sharing disclosure to Anthropic.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
