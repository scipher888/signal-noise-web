import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e82-validation-status', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepMind oversight agent', 'quote': 'the findings remain an early company self-assessment with limited independent validation so far'}


def check(ctx):
    return ctx.require('framing', r'Company-reported early assessment.*independent replication not established')


if __name__ == '__main__':
    run_cli(CLAIM, check)
