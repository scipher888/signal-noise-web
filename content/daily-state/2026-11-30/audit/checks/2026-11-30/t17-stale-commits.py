import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't17-stale-commits', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Selune', 'quote': 'freshness leases that block stale commits'}


def check(ctx):
    return ctx.require('iohk_charles', r'signed freshness lease ties each agent to what it actually knows', r'agent working from stale context cannot flush, commit or purge')


if __name__ == '__main__':
    run_cli(CLAIM, check)
