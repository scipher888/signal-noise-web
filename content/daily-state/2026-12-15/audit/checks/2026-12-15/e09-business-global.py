import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-business-global', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Skydive', 'quote': 'for Business Premium users globally'}


def check(ctx):
    return ctx.require('openai', r'all Business Premium users globally')


if __name__ == '__main__':
    run_cli(CLAIM, check)
