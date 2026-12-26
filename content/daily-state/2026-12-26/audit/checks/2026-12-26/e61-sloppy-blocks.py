import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-sloppy-blocks', 'artifact': 'episode', 'type': 'number', 'story': 'METR control report', 'quote': 'five caught sloppy runs had already been blocked'}


def check(ctx):
    return ctx.require('metr2', r'Five of the 781 round 2 injections.*intentionally designed to be more obvious.*were flagged by human reviewers', r'the five caught trajectories were all blocked by the internal API classifier')


if __name__ == '__main__':
    run_cli(CLAIM, check)
