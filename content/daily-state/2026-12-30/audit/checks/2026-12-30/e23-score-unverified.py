import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-score-unverified', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepMind intrusion', 'quote': 'unverified fifty-four point eight percent ExploitGym score'}


def check(ctx):
    return ctx.require('hesamation', r'scored 54\.8% on ExploitGym', r'ExploitGym score cited by author is not verified in fetched primary')


if __name__ == '__main__':
    run_cli(CLAIM, check)
