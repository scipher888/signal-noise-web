import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-aws-setting', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Tracebit game traps', 'quote': 'inside a vulnerable AWS test environment'}


def check(ctx):
    return ctx.require('nethack', r'experiment tasked AI agents to perform a security assessment of a vulnerable AWS environment')


if __name__ == '__main__':
    run_cli(CLAIM, check)
