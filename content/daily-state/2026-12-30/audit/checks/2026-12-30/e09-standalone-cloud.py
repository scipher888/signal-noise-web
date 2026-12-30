import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-standalone-cloud', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepMind intrusion', 'quote': 'standalone cloud testing environment'}


def check(ctx):
    return ctx.require('deepmind', r'cyber intrusion into a standalone cloud testing environment')


if __name__ == '__main__':
    run_cli(CLAIM, check)
