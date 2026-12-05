import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot1-anthropic-company-reported', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Anthropic model scaling', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'company-reported pretraining loss curves, internal AECI capability values, and automated alignment audit scores')
    p = r'\bAnthropic\b[^.!?]{0,50}\b(?:reported|disclosed|published)\b[^.!?]{0,100}\b(?:Claude|compute|loss|audits?)\b|\bcompany[- ]reported\b[^.!?]{0,100}\b(?:Anthropic|Claude|AECI)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify Anthropic as the source of its own measurements.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
