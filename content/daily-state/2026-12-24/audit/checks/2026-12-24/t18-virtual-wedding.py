import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't18-virtual-wedding', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'OpenAI EIM-1 investigation', 'quote': 'virtual wedding'}


def check(ctx):
    return ctx.require('openai22', r'Players attended the wedding at a virtual lake')


if __name__ == '__main__':
    run_cli(CLAIM, check)
