import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-benign-reasoning', 'artifact': 'episode', 'type': 'qualifier', 'story': 'METR audit', 'quote': 'may select for benign-looking reasoning'}


def check(ctx):
    return ctx.require('metr', r'That selects for reasoning that looks benign')


if __name__ == '__main__':
    run_cli(CLAIM, check)
