import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-software-cause', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Efficiency gains', 'quote': 'mostly from software improvements'}


def check(ctx):
    return ctx.require('openai', r'Most of that came from improvements to our software')


if __name__ == '__main__':
    run_cli(CLAIM, check)
