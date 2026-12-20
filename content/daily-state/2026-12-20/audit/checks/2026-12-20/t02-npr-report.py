import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-npr-report', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Court filings', 'quote': 'court filings detailed by NPR'}


def check(ctx):
    return ctx.require('framing', r'framing \(NPR\): News report on sworn declarations in a four-state attorneys general lawsuit')


if __name__ == '__main__':
    run_cli(CLAIM, check)
