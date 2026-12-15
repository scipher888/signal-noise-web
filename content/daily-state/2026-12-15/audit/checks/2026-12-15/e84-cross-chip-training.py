import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e84-cross-chip-training', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepSeek Flash', 'quote': 'Jointly trained on Nvidia and Ascend 950DT GPUs'}


def check(ctx):
    return ctx.require('deepseek', r'DeepSeek V4\.1 Flash was jointly trained on NVIDIA and Ascend 950DT GPUs.*DeepSeek-V4\.1-Flash-1214')


if __name__ == '__main__':
    run_cli(CLAIM, check)
