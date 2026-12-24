import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-shlegeris-warning', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'METR Anthropic audit', 'quote': 'Buck Shlegeris warns that employees oversee a ten-times-larger agent shadow company while filtering reasoning before reinforcement learning may select for benign-looking traces'}


def check(ctx):
    return ctx.require('metr', r'Buck Shlegeris', r'Sam Marks says:', r'company of thousands of humans.*wrangle a 10x larger .shadow company. of AI agents', r'Before RL, Anthropic trains each new model.*after filtering', r'Some of those filters can see the chain of thought', r'That selects for reasoning that looks benign', note='The estimate is from Sam Marks as quoted by Shlegeris; the filtering concern is Shlegeris’s analysis.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
