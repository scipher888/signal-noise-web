import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e105-august-cofounders', 'artifact': 'episode', 'type': 'attribution', 'story': 'Discovery Loop', 'quote': 'co-founding Discovery Loop in August with Sanjay Ghemawat, Oriol Vinyals, and Quoc Le'}


def check(ctx):
    return ctx.require('jeff', r'co-founder and CEO of Discovery Loop, which I co-founded in August 2026 with Sanjay Ghemawat, Oriol Vinyals, and Quoc Le')


if __name__ == '__main__':
    run_cli(CLAIM, check)
