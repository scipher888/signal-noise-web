import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-days-to-restore', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Claude access', 'quote': 'within days'}


def check(ctx):
    return ctx.require('spacex', r'Tesla got its access back a few days later')


if __name__ == '__main__':
    run_cli(CLAIM, check)
