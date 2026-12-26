import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-unutmaz', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude protein data', 'quote': 'commentator Derya Unutmaz urged biologists to drop Claude'}


def check(ctx):
    return ctx.require('deryatr_', r'Major warning to all biomedical scientists and institutions: STOP.*using Anthropic Claude models', r'External commentator reacting to Fang Wu')


if __name__ == '__main__':
    run_cli(CLAIM, check)
