import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot1-anthropic-company-reported', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Anthropic Model Seven', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported risk assessment; not independent replication')
    return ctx.ok('framing', q) if ctx.art_has(r'company-reported (?:risk assessment|update)|Anthropic.s own (?:risk )?assessment') else ctx.fail('framing', q, 'Identify the risk update as company-reported.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
