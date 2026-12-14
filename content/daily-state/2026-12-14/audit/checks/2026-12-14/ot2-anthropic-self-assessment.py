import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot2-anthropic-self-assessment', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Anthropic risk update', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported risk assessment; not independent replication')
    return ctx.ok('framing', q) if ctx.art_has(r'Anthropic.{0,160}(?:company.reported|its own risk assessment|self.reported).{0,180}(?:not independently replicated|not independent replication|no independent replication)') else ctx.fail('framing', q, 'Specify that this is Anthropic’s own risk assessment, not independent replication.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
