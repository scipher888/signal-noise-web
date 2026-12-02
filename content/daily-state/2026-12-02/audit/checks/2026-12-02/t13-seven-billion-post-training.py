import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't13-seven-billion-post-training', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'PocketRL', 'quote': 'post-train a 7-billion-parameter model'}


def check(ctx):
    return ctx.require('pocketrl', r'common to post-train large language models with reinforcement learning with verifiable rewards', r'PocketRL, a low-cost, memory-efficient RLVR code base that trains a 7B model')


if __name__ == '__main__':
    run_cli(CLAIM, check)
