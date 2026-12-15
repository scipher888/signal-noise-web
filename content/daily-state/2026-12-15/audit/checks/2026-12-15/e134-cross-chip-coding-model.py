import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e134-cross-chip-coding-model', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepSeek Flash', 'quote': 'Jointly training a capable parallel-tool coding model across Nvidia and Ascend chips'}


def check(ctx):
    return ctx.require('deepseek', r'DeepSeek V4\.1 Flash was jointly trained on NVIDIA and Ascend 950DT GPUs', r'the new model uses parallel tool calls', r'Terminal Bench 4\.1: 61\.1\b', note='The benchmark is evidence of reported coding performance, not a universal capability judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
