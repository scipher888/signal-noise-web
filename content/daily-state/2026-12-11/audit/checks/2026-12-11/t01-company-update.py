import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't01-company-update', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Anthropic Model Seven', 'quote': 'company-reported update'}


def check(ctx):
    return ctx.require('framing', r'Company-reported risk assessment; not independent replication')


if __name__ == '__main__':
    run_cli(CLAIM, check)
