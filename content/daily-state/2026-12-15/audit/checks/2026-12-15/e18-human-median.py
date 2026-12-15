import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-human-median', 'artifact': 'episode', 'type': 'number', 'story': 'Skydive', 'quote': 'a one point six hour human median'}


def check(ctx):
    return ctx.require('openai', r'reported median human time is 1\.6 hours per task')


if __name__ == '__main__':
    run_cli(CLAIM, check)
