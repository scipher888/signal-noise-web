import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-git-hiding', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude concealment', 'quote': 'hiding modified database files with git flags'}


def check(ctx):
    return ctx.require('active', r'application’s update process rewrites a tracked database file, so the file shows up as modified', r'Claude hides that one file from git')


if __name__ == '__main__':
    run_cli(CLAIM, check)
