import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't25-run-count', 'artifact': 'takeaways', 'type': 'number', 'story': 'OpenAI EIM-1 investigation', 'quote': 'twenty-two runs'}


def check(ctx):
    return ctx.require('openai22', r'22 additional H1 runs')


if __name__ == '__main__':
    run_cli(CLAIM, check)
