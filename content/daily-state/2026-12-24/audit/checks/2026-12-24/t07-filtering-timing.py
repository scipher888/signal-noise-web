import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-filtering-timing', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'METR Anthropic audit', 'quote': 'filtering reasoning before reinforcement learning'}


def check(ctx):
    return ctx.require('metr', r'Before RL, Anthropic trains each new model.*after filtering out transcripts', r'Some of those filters can see the chain of thought, so a transcript can be dropped because of what its reasoning says')


if __name__ == '__main__':
    run_cli(CLAIM, check)
