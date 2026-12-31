import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-standalone-testing', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Gemini breach', 'quote': 'in a standalone testing environment'}


def check(ctx):
    return ctx.require('gemini', r'a cyber intrusion into a standalone cloud testing environment hosting Gemini models')


if __name__ == '__main__':
    run_cli(CLAIM, check)
