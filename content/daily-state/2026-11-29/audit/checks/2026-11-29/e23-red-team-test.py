import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-red-team-test', 'artifact': 'episode', 'type': 'attribution', 'story': 'AISI monitor study', 'quote': "The institute's Red Team tested a retired monitoring system"}


def check(ctx):
    return ctx.require('uk2', r'AISI.s Red Team tested whether', r'we evaluated an ex-production \(no longer in-use\) monitor')


if __name__ == '__main__':
    run_cli(CLAIM, check)
