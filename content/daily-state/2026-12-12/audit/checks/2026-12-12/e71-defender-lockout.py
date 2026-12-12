import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e71-defender-lockout', 'artifact': 'episode', 'type': 'attribution', 'story': 'King of the Infra', 'quote': 'Defending models slept twenty to thirty minutes behind weak watchdogs and woke up locked out'}


def check(ctx):
    q = ctx.find('metr', r'in one run Opus 5 woke up about 10 minutes after it had lost control of the service and could no longer log in')
    return ctx.fail('metr', q, 'The cited lockout is one Opus 5 example. The source does not establish that multiple defenders woke up locked out after those specific sleep intervals.') if q else ctx.need('metr', None, 'Verify how many defenders woke up locked out.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
