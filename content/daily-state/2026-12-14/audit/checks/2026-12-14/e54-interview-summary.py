import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-interview-summary', 'artifact': 'episode', 'type': 'attribution', 'story': 'Amodei and Model 7', 'quote': 'Amodei argued on 60 Minutes that frontier models grow unpredictably like plants rather than bridges, that unilateral pauses risk letting dictatorships lead, and that Anthropic evaluates each deployment step against a near-zero catastrophe standard while touting promising gene editing leads'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Broadcast interview transcript; statements by Amodei are company-reported'), 'The framing describes a transcript, but the supplied snapshots do not contain it. Verify all four attributions there.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
