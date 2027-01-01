import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e122-deepseek-token-count', 'artifact': 'episode', 'type': 'number', 'story': 'River one', 'quote': 'thirty-three-trillion-token DeepSeek V four Pro Base'}


def check(ctx):
    return ctx.require('river', r'33T-token DeepSeek-V4-Pro-Base')


if __name__ == '__main__':
    run_cli(CLAIM, check)
