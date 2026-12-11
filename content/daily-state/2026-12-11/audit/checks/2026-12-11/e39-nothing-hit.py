import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-nothing-hit', 'artifact': 'episode', 'type': 'quote', 'story': 'Model Seven evaluation', 'quote': 'nothing hit'}


def check(ctx):
    return ctx.require('asad0801', r'reported "nothing hit\."')


if __name__ == '__main__':
    run_cli(CLAIM, check)
