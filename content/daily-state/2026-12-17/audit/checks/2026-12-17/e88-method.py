import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e88-method', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Requesty benchmark', 'quote': 'a single-run vendor test on its own Go repository across differing serving dates'}


def check(ctx):
    return ctx.require('framing', r'Single-run vendor benchmark on Requesty.s own Go backend repository.*different run dates across leaderboard entries')


if __name__ == '__main__':
    run_cli(CLAIM, check)
