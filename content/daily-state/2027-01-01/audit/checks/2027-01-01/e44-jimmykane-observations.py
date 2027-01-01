import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-jimmykane-observations', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI telemetry', 'quote': 'GitHub observations by jimmykane'}


def check(ctx):
    return ctx.require('chatgpt2', r'\bjimmykane\b', r'I have four matching live network observations from the controlled synthetic tests')


if __name__ == '__main__':
    run_cli(CLAIM, check)
