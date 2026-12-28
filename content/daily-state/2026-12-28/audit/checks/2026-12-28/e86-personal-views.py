import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e86-personal-views', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Graczyk oversight clash', 'quote': 'he speaks only for himself'}


def check(ctx):
    return ctx.require('anthropic2', r'Graczyk, for his part, says he speaks for himself')


if __name__ == '__main__':
    run_cli(CLAIM, check)
