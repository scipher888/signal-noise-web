import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-qwen-maker', 'artifact': 'episode', 'type': 'attribution', 'story': 'Agent security', 'quote': "Alibaba's Qwen model"}


def check(ctx):
    return ctx.require('framing', r'Alibaba.s Qwen model', note='The supplied scan does not name the model or its maker.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
