import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e109-automation-focus', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Discovery Loop', 'quote': 'to automate machine learning research, engineering, and chip design'}


def check(ctx):
    return ctx.require('jeff', r'initial focus on automating ML research, ML engineering, and chip design', note='Engineering here specifically means ML engineering.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
