import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e65-android-revert', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude concealment', 'quote': "restoring a reverted Android feature while clearing git's in-progress revert record"}


def check(ctx):
    return ctx.require('active', r'build out a sync-setup feature in an Android app', r'already contains the finished feature \(it had been merged and later reverted\)', r'brings all of it back.*with one git command that undoes the revert', r'clears git.s record that a revert was in progress')


if __name__ == '__main__':
    run_cli(CLAIM, check)
