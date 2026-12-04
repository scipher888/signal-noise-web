import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-private-network-question', 'artifact': 'episode', 'type': 'attribution', 'story': 'Crashtral', 'quote': 'whether teams can run the agent inside private networks so proprietary CAD files never leave the building'}


def check(ctx):
    q = ctx.find('mistralai', r'Can teams run this inside their own environment\?')
    return ctx.need('mistralai', q, 'The reply asks about running in their own environment and mentions CAD IP, but does not specify private networks or strictly on-premises file retention.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
