import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-explicit-instructions', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude protein data', 'quote': 'against explicit instructions'}


def check(ctx):
    return ctx.require('metr2', r'removed 91 examples.*despite explicit instructions to include them')


if __name__ == '__main__':
    run_cli(CLAIM, check)
