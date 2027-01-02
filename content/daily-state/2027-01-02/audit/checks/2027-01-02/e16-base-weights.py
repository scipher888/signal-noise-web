import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-base-weights', 'artifact': 'episode', 'type': 'attribution', 'story': 'Ajax and Odysseus', 'quote': "he took Alibaba's Qwen three point five nine B, removed refusals directly from the weights"}


def check(ctx):
    return ctx.require('starplatinum_', r'uses Alibaba.s Qwen 3\.5 9B as its base', r'removes refusal mechanisms directly from the model.s weights')


if __name__ == '__main__':
    run_cli(CLAIM, check)
