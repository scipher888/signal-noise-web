import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-mollick', 'artifact': 'episode', 'type': 'attribution', 'story': 'Agent scaling', 'quote': 'Commentator Ethan Mollick highlights that work taking a month now takes an afternoon'}


def check(ctx):
    return ctx.require('emollick', r'work that used to take a month now takes an afternoon', r'Not all tasks are like this yet')


if __name__ == '__main__':
    run_cli(CLAIM, check)
