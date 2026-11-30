import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-qwen-team', 'artifact': 'episode', 'type': 'attribution', 'story': 'Qwen Audio', 'quote': "Alibaba's Qwen team applied a parallel split to live speech"}


def check(ctx):
    return ctx.require('alibaba_qwen', r'Official Alibaba Qwen account announcing its own managed service', r'full-duplex real-time speech model', r'parallel conversation and task execution')


if __name__ == '__main__':
    run_cli(CLAIM, check)
