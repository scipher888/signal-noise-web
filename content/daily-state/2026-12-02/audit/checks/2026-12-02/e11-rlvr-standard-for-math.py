import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-rlvr-standard-for-math', 'artifact': 'episode', 'type': 'qualifier', 'story': 'PocketRL', 'quote': 'Reinforcement learning with verifiable rewards has become standard for sharpening math and reasoning models'}


def check(ctx):
    q = ctx.find('pocketrl', r'It is now common to post-train large language models with reinforcement learning with verifiable rewards')
    return ctx.need('pocketrl', q, 'The abstract says RLVR post-training is common for LLMs, not that it is standard specifically for math and reasoning models.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
