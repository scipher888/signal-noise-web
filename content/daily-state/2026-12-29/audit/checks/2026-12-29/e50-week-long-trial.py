import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-week-long-trial', 'artifact': 'episode', 'type': 'number', 'story': 'Developer boycott', 'quote': 'week-long trial'}


def check(ctx):
    return ctx.require('gergelyorosz', r'Running an experiment: I won.t use Claude\s*\(or any Anthropic product\) for the next week')


if __name__ == '__main__':
    run_cli(CLAIM, check)
