import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-agent-count', 'artifact': 'episode', 'type': 'number', 'story': 'Organizational Agents', 'quote': 'twenty-five thousand agents'}


def check(ctx):
    return ctx.require('mollick', r'In one project of mine, 25,000 agents coordinated with each other')


if __name__ == '__main__':
    run_cli(CLAIM, check)
