import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-stage-one-drop', 'artifact': 'episode', 'type': 'number', 'story': 'METR control report', 'quote': 'ninety-four percent of its five hundred sixty-eight stage-one-flagged attacks were dropped before human review'}


def check(ctx):
    return ctx.require('metr2', r'Of the 568 attacks that were flagged by the first stage of async monitoring, 94% were dropped', r'This left 34 that were shown to human reviewers')


if __name__ == '__main__':
    run_cli(CLAIM, check)
