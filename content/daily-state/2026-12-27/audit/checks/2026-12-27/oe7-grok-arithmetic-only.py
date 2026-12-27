import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe7-grok-arithmetic-only', 'artifact': 'episode', 'type': 'objection', 'story': 'Grok claims', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'separating vendor-posted pre-release claims.*arithmetic checks')
    if not ctx.art_has(r'(?s)(?:arithmetic|math|cost estimate).{0,180}(?:not the (?:premises|inputs)|assumed inputs|unverified inputs|if (?:the|those) (?:figures|inputs|assumptions)|conditional on)|(?:assuming|based on (?:assumed|unverified)).{0,160}(?:244 million|two hundred forty-four million)'):
        return ctx.fail('framing', q, 'Say explicitly that checking the cost arithmetic does not verify its inputs.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
