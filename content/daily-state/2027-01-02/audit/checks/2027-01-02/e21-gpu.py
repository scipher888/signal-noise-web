import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-gpu', 'artifact': 'episode', 'type': 'number', 'story': 'Ajax and Odysseus', 'quote': 'reinforcement learning on one ninety-six gigabyte GPU'}


def check(ctx):
    return ctx.require('blueemi99', r'single RTX PRO 6000 \(96 GB\).*GRPO reinforcement learning')


if __name__ == '__main__':
    run_cli(CLAIM, check)
