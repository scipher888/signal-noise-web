import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e78-meta-index-score', 'artifact': 'episode', 'type': 'number', 'story': 'Muse Glimmer 1.5', 'quote': 'thirty-one on Intelligence Index five point one'}


def check(ctx):
    return ctx.require('artificialanlys2', r'Muse Glimmer 1\.5 scores 31 on the Artificial Analysis Intelligence Index v5\.1')


if __name__ == '__main__':
    run_cli(CLAIM, check)
