import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't16-signed-leases', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Selune', 'quote': 'signed freshness leases'}


def check(ctx):
    return ctx.require('iohk_charles', r'A signed freshness lease ties each agent')


if __name__ == '__main__':
    run_cli(CLAIM, check)
