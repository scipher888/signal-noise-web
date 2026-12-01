import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-useful-work', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI Teammates', 'quote': 'The agent completed useful work'}


def check(ctx):
    return ctx.require('mollick', r'having an agent help with work was really useful and it got a lot of work done')


if __name__ == '__main__':
    run_cli(CLAIM, check)
