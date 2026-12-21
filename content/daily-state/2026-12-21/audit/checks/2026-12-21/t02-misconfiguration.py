import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-misconfiguration', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'EIM1 training disclosure', 'quote': 'misconfigured EIM1 agents'}


def check(ctx):
    return ctx.require('openai', r'team of agents powered by EIM1', r'An employee misconfigured the team of agents')


if __name__ == '__main__':
    run_cli(CLAIM, check)
