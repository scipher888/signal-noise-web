import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e135-cross-silicon-trend', 'artifact': 'episode', 'type': 'opinion', 'story': 'DeepSeek Flash', 'quote': 'cross-silicon training is maturing under hardware constraints'}


def check(ctx):
    return ctx.need('deepseek', ctx.find('deepseek', r'jointly trained on NVIDIA and Ascend 950DT GPUs'), 'One release does not establish a trend or the influence of hardware constraints.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
