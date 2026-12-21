import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-agent-setup', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM1 incident', 'quote': 'On December 17th, an employee set up tens of EIM1 agents on a shared message board for chip and kernel optimization'}


def check(ctx):
    return ctx.require('openai', r'On December 17, an OpenAI employee created a team of tens of EIM1 agents for chip and kernel optimization work', r'The employee set up a shared message board for the agents')


if __name__ == '__main__':
    run_cli(CLAIM, check)
