import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-metr-nonprofit', 'artifact': 'episode', 'type': 'qualifier', 'story': 'METR case studies', 'quote': 'evaluation nonprofit METR'}


def check(ctx):
    return ctx.require('metr', r'METR \(pronounced “meter”\) is a nonprofit that studies the most advanced AI agents')


if __name__ == '__main__':
    run_cli(CLAIM, check)
