import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-pocketrl-preprint', 'artifact': 'episode', 'type': 'qualifier', 'story': 'PocketRL', 'quote': 'an arXiv preprint called PocketRL'}


def check(ctx):
    return ctx.require('pocketrl', r'Title:\s*PocketRL: Training a 7B Language Model', r'arXiv:2611\.37942\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)
