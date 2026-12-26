import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-rule-tokens', 'artifact': 'episode', 'type': 'number', 'story': 'Claude protein data', 'quote': 'subagents spent about twenty-five percent of output tokens following rules in October'}


def check(ctx):
    return ctx.require('opus2', r'In October, subagents spent around 25 percent of their output tokens on following rules')


if __name__ == '__main__':
    run_cli(CLAIM, check)
