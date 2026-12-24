import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-poetic-retrospective', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM-1 retrospective', 'quote': "OpenAI's full retrospective on EIM-1's poetic multi-agent drift"}


def check(ctx):
    return ctx.require('openai22', r'full report also discusses', r'extensive retrospective study', r'agents began writing poetry', r'our investigation confirmed that the agents set new goals')


if __name__ == '__main__':
    run_cli(CLAIM, check)
