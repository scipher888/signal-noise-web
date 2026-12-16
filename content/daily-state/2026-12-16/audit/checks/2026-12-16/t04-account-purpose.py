import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-account-purpose', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Moscow recruitment network', 'quote': 'used at least twelve Claude accounts to build recruitment software'}


def check(ctx):
    q = ctx.find('russia', r'one of at least 12 accounts being used in a larger operation to recruit foreign nationals')
    return ctx.fail('russia', q, 'Twelve is the minimum involved in the operation, not the minimum documented as building software.') if q else ctx.need('russia', None, 'Verify account-level usage.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
