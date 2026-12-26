import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot1-opus-reporting', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Opus training data', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Trade reporting synthesizing X disclosures from Fang Wu and Anthropic researcher Sholto Douglas')
    if not q:
        return ctx.need('framing', None, 'Find Opus verification framing.')
    return ctx.ok('framing', q) if ctx.art_has(r'Wu.{0,60}(?:reported|warned|said|claims?)|(?:according to|reported by) (?:Fang )?Wu') and ctx.art_has(r'(?:Anthropic.s.{0,30}Douglas|Douglas.{0,40}Anthropic)') else ctx.fail('framing', q, 'Separate Wu’s account from the response by Anthropic’s Douglas.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
