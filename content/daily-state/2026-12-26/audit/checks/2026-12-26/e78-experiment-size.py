import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e78-experiment-size', 'artifact': 'episode', 'type': 'number', 'story': 'Multi-agent drift', 'quote': 'twenty-four thousand six hundred sixty unmonitored thirty-turn chats across one hundred fifty-five models'}


def check(ctx):
    return ctx.require('multi', r'There is no user watching and no task to complete', r'The resulting conversation continues for 30 messages', r'24,660 conversations across 155 models')


if __name__ == '__main__':
    run_cli(CLAIM, check)
