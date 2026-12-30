import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe4-umber-disclosure-context', 'artifact': 'episode', 'type': 'objection', 'story': 'Anthropic telemetry and retention', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Reported journalism quoting Anthropic.s support disclosure on the Dec 15–27 Umber Finch test')
    p = r'(?:Anthropic (?:said|says|states|described)|Anthropic.s (?:support|disclosure)|The Verge)[^.!?\n]{0,180}(?:Umber Finch|fraud prevention test|fraud-prevention test)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Attribute the Umber Finch test account to Anthropic’s disclosure or coverage of it.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
