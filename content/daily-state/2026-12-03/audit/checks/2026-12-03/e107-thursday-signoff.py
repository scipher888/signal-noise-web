import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e107-thursday-signoff', 'artifact': 'episode', 'type': 'attribution', 'story': 'Sign-off', 'quote': 'the Daily State of AI for Thursday'}


def check(ctx):
    return ctx.need('binji_x', ctx.find('binji_x', r'Happy Thursday!'), 'The greeting does not identify the show or its edition.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
