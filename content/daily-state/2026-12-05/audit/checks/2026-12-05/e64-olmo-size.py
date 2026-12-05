import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e64-olmo-size', 'artifact': 'episode', 'type': 'number', 'story': 'FLUNG 8B', 'quote': 'seven billion parameter autoregressive models like OLMo 3'}


def check(ctx):
    return ctx.require('bfl', r'autoregressive baselines trained on much larger budgets such as OLMo 3 7B')


if __name__ == '__main__':
    run_cli(CLAIM, check)
