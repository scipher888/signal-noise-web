import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-loss-cap-incentives', 'artifact': 'episode', 'type': 'opinion', 'story': 'Loss as a safety gate', 'quote': 'capping loss invites gaming or pushes labs toward heavy reinforcement learning on smaller models'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'The natural result would be swarms of small, cheap models that have been optimized very hard with RL'), 'This is a predicted incentive effect, not an observed outcome.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
