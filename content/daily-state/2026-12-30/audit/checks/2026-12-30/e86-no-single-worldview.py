import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e86-no-single-worldview', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude constitution', 'quote': 'without aligning Claude to any single worldview'}


def check(ctx):
    return ctx.require('claude22', r'This work isn.t about aligning our models with any one tradition.s worldview', note='Statement of purpose, not proof about achieved model behavior.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
