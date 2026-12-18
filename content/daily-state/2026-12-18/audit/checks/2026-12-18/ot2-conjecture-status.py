import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot2-conjecture-status', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Anthropic conjecture catalog', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'unconfirmed by experiment except for preliminary internal tests on four candidates')
    return ctx.ok('framing', q) if ctx.art_has(r'(?i)unconfirmed|not yet experimentally confirmed') and ctx.art_has(r'(?i)(?:four|4)[^.!?]*(?:early|preliminary)[^.!?]*(?:in-house|internal)|(?:early|preliminary)[^.!?]*(?:in-house|internal)[^.!?]*(?:four|4)\b') else ctx.fail('framing', q, 'Convey the unconfirmed status and preliminary in-house support for four candidates.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
