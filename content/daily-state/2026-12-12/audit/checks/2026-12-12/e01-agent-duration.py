import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e01-agent-duration', 'artifact': 'episode', 'type': 'number', 'story': 'Agent calibration', 'quote': 'an AI agent can grind on a problem for twenty-four hours'}


def check(ctx):
    return ctx.require('openai2', r'Astra can work for up to 24 hours to work on complex tasks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
