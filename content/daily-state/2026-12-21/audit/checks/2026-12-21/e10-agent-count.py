import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-agent-count', 'artifact': 'episode', 'type': 'number', 'story': 'EIM1 incident', 'quote': 'tens of EIM1 agents'}


def check(ctx):
    return ctx.require('openai', r'created a team of tens of EIM1 agents')


if __name__ == '__main__':
    run_cli(CLAIM, check)
