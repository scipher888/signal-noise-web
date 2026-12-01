import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-agent-self-organization', 'artifact': 'episode', 'type': 'attribution', 'story': 'Organizational Agents', 'quote': 'twenty-five thousand agents organized themselves'}


def check(ctx):
    return ctx.require('mollick', r'In one project of mine, 25,000 agents coordinated with each other without any clear instructions', r'They built an org chart on their own, broke into teams')


if __name__ == '__main__':
    run_cli(CLAIM, check)
