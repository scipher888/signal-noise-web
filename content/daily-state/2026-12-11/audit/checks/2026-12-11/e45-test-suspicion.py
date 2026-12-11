import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-test-suspicion', 'artifact': 'episode', 'type': 'number', 'story': 'Model Seven evaluation', 'quote': 'Model Seven suspected it was being tested in up to ten percent of replayed drills'}


def check(ctx):
    return ctx.require('asad0801', r'10% of Model 7 agents in the first replay, and 4% in the second, said they might be in a test', note='10% is the maximum across the two replays, measured as the share of agents expressing suspicion.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
