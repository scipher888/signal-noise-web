import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-rl-intermediate', 'artifact': 'episode', 'type': 'number', 'story': 'AISI monitor study', 'quote': 'Reinforcement learning pushed missed attacks to 5.1 percent after 5,500 runs'}


def check(ctx):
    return ctx.require('uk2', r'(?:RL|reinforcement learning).*?(?:5\.1%.*5,?500 runs|5,?500 runs.*5\.1%)', note='A generic reference to run counts does not establish this data point.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
