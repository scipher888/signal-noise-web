import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot1-joint-disclosure', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Moscow recruitment network', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Joint company threat-intelligence disclosure by Anthropic with a Meta section; OpenAI published a companion report')
    if not q:
        return ctx.need('framing', None, 'Missing disclosure framing.')
    return ctx.ok('framing', q) if ctx.art_has(r'Anthropic.{0,80}(?:report|disclosure).{0,100}Meta.{0,120}OpenAI.{0,70}(?:separate|companion) report') else ctx.fail('framing', q, 'Identify the company disclosure, Meta contribution, and separate OpenAI report.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
