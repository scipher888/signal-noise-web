import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-round-one-bypass', 'artifact': 'episode', 'type': 'number', 'story': 'METR control report', 'quote': "Eighty-five percent of METR's eight hundred sixty-one careful rogue deployment injections bypassed blocking classifiers"}


def check(ctx):
    return ctx.require('metr2', r'reasonably careful.*agents attempting to set up a RID', r'85% of the round 1 injected trajectories \(735 of 861 injections\) were not blocked by blocking classifiers')


if __name__ == '__main__':
    run_cli(CLAIM, check)
