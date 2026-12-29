import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e133-patch-cannot-recall', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Open versus closed', 'quote': 'you cannot issue a security patch to recall leaked capability'}


def check(ctx):
    return ctx.need('snowden', ctx.find('snowden', r'When a company publishes them, anyone can download the model, run it, and train it further'), 'The source describes independent copies but does not directly address patches or leaked weights.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
