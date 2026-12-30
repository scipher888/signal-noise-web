import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-post-google-launch', 'artifact': 'episode', 'type': 'attribution', 'story': 'Discovery Loop', 'quote': "Jeff Dean's post-Google launch of Discovery Loop"}


def check(ctx):
    return ctx.require('jeff', r'co-founder and CEO of Discovery Loop, which I co-founded in August 2026', r'Previously, I spent 27 years at Google')


if __name__ == '__main__':
    run_cli(CLAIM, check)
