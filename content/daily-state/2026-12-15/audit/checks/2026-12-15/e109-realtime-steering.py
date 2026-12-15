import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e109-realtime-steering', 'artifact': 'episode', 'type': 'comparison', 'story': 'Skydive', 'quote': 'shifting the human role from waiting on background batches to steering in real time'}


def check(ctx):
    return ctx.require('danshipper', r'innovating on the human-in-the-loop experience, instead of long asynchronous runs', r'persistent agent that can work with you in real time', note='Supported as the early tester’s comparison, not a measured change in user behavior.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
