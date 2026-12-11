import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-independent-testing', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Anthropic Model Seven', 'quote': 'without independent testing'}


def check(ctx):
    q = ctx.find('framing', r'Company-reported risk assessment; not independent replication')
    return ctx.need('framing', q, 'Lack of independent replication of this update does not establish that no independent testing occurred.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
