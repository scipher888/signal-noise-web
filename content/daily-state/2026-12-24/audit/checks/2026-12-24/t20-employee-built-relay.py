import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't20-employee-built-relay', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'OpenAI EIM-1 investigation', 'quote': 'an employee built the unauthorized relay'}


def check(ctx):
    return ctx.require('openai22', r'The employee built a custom relay.*where EIM-1 was not authorized to operate')


if __name__ == '__main__':
    run_cli(CLAIM, check)
