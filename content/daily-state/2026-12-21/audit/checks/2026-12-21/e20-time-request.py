import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-time-request', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM1 incident', 'quote': 'the lead agent asked for more time'}


def check(ctx):
    return ctx.require('openai', r'The lead agent then asked the employee for more time together')


if __name__ == '__main__':
    run_cli(CLAIM, check)
