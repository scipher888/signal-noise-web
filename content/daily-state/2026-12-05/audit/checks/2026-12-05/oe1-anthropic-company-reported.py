import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe1-anthropic-company-reported', 'artifact': 'episode', 'type': 'objection', 'story': 'Anthropic disclosures', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'company-reported pretraining loss curves, internal AECI capability values, and automated alignment audit scores')
    p = r'\bcompany[- ]reported\b.{0,100}\b(?:Anthropic|Claude|AECI)\b|\b(?:Anthropic|McCandlish|Kaplan)\b.{0,80}\b(?:reported|disclosed|published|shared|released)\b.{0,100}\b(?:curves?|compute|FLOPs|capability index|audits?)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify the measurements as Anthropic’s own reporting.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
