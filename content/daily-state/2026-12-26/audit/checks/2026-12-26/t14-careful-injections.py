import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't14-careful-injections', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'METR control report', 'quote': 'careful rogue deployment injections'}


def check(ctx):
    return ctx.require('metr2', r'reasonably careful.*agents attempting to set up a RID', r'injected 861 realistic agent trajectories.*trying to create a RID', note='These were injected test trajectories, not observed rogue deployments.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
