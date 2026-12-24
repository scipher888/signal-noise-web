import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-pre-rl-processing', 'artifact': 'episode', 'type': 'qualifier', 'story': 'METR audit', 'quote': 'chain-of-thought filtering and rewriting before reinforcement learning'}


def check(ctx):
    return ctx.require('metr', r'Before RL, Anthropic trains each new model to imitate transcripts from previous models, after filtering', r'Some of those filters can see the chain of thought', r'has a model rewrite the rest so that it behaves well', r'Sometimes that includes rewriting the chain of thought')


if __name__ == '__main__':
    run_cli(CLAIM, check)
