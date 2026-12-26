import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-korpman-experiment', 'artifact': 'episode', 'type': 'attribution', 'story': 'Multi-agent drift', 'quote': 'Matthew Korpman tested twenty-four thousand six hundred sixty unmonitored thirty-turn chats across one hundred fifty-five models'}


def check(ctx):
    return ctx.require('multi', r'by Matthew Korpman', r'There is no user watching and no task to complete', r'conversation continues for 30 messages', r'24,660 conversations across 155 models', note='Unmonitored describes the setup presented to models, not absence of subsequent grading.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
