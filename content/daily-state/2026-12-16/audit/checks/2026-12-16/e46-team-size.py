import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-team-size', 'artifact': 'episode', 'type': 'number', 'story': 'Agent scaling', 'quote': 'seventy-two percent of agents work in teams of ten or more'}


def check(ctx):
    return ctx.require('anthropic', r'share of agents working on projects in teams of 10 or more rose from 1% in March to 72% in October')


if __name__ == '__main__':
    run_cli(CLAIM, check)
