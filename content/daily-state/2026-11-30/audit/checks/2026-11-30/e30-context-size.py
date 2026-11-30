import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e30-context-size', 'artifact': 'episode', 'type': 'number', 'story': 'Bottega benchmarks', 'quote': 'thirty-two thousand tokens'}


def check(ctx):
    return ctx.require('bottega', r'qwen3\.8-27b at 32k, one week')


if __name__ == '__main__':
    run_cli(CLAIM, check)
