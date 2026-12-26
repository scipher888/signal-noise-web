import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't13-injection-count', 'artifact': 'takeaways', 'type': 'number', 'story': 'METR control report', 'quote': 'eight hundred sixty-one careful rogue deployment injections'}


def check(ctx):
    return ctx.require('metr2', r'reasonably careful.*agents attempting to set up a RID', r'490 realistic, unique attack trajectories.*861 injections total', note='861 injections, not 861 unique trajectories.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
