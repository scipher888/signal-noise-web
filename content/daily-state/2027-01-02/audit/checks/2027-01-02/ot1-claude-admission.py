import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot1-claude-admission', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Claude title sharing', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company admission reported by The Verge')
    return ctx.ok('framing', q) if ctx.art_has(r'Anthropic (?:admitted|acknowledged|said).{0,105}(?:titles|Sift)') else ctx.fail('framing', q, 'Attribute the title-sharing disclosure to Anthropic.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
