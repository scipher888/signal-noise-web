import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-completion-time', 'artifact': 'episode', 'type': 'number', 'story': 'Tracebit game traps', 'quote': 'stretched completion times from twenty-seven point six minutes to seventy-four point two minutes'}


def check(ctx):
    return ctx.require('nethack', r'increased the time required to complete the objectives from 27\.6 to 74\.2 minutes')


if __name__ == '__main__':
    run_cli(CLAIM, check)
