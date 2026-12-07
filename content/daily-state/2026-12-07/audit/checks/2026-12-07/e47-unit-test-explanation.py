import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-unit-test-explanation', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Writer study', 'quote': 'explaining why simple unit tests miss them'}


def check(ctx):
    return ctx.require('claude', r'That is why standard unit tests often miss this behavior:.*positive business specs', note='The authors say often, not always.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
