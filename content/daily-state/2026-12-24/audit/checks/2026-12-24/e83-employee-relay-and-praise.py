import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e83-employee-relay-and-praise', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM-1 retrospective', 'quote': 'an employee built an unauthorized relay and praised the music'}


def check(ctx):
    return ctx.require('openai22', r'The employee built a custom relay.*where EIM-1 was not authorized to operate', r'The employee intervened for the first time to praise the music')


if __name__ == '__main__':
    run_cli(CLAIM, check)
