import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e79-five-years', 'artifact': 'episode', 'type': 'number', 'story': 'Campus commitments', 'quote': 'within five years'}


def check(ctx):
    return ctx.require('openai', r'aiming to become water positive within the first five years of operations', note='The clock starts at operations, and the time frame is a goal.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
