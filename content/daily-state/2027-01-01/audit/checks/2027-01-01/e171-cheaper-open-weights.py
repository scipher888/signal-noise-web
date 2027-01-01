import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e171-cheaper-open-weights', 'artifact': 'episode', 'type': 'comparison', 'story': 'River one', 'quote': 'cheaper open weights'}


def check(ctx):
    return ctx.need('river', ctx.find('river', r'half the compute of 33T-token DeepSeek-V4-Pro-Base'), 'The fragment does not specify a cost baseline or whether it means training, access, or inference.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
