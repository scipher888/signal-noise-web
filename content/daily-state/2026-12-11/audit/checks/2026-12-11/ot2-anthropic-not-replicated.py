import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot2-anthropic-not-replicated', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Anthropic Model Seven', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported risk assessment; not independent replication')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Anthropic|Model Seven|Model 7|company-reported update)[^.!?]{0,180}(?:not independently (?:replicated|verified)|without independent testing|no independent replication|not independent replication)') else ctx.fail('framing', q, 'Disclose the lack of independent replication for the Anthropic assessment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
