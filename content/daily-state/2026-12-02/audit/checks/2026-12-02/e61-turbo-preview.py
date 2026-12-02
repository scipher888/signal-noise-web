import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-turbo-preview', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Ergo', 'quote': 'a preview Turbo mode'}


def check(ctx):
    return ctx.require('amazon', r'In Turbo mode, available in limited preview')


if __name__ == '__main__':
    run_cli(CLAIM, check)
