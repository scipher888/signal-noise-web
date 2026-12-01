import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e02-team-size', 'artifact': 'episode', 'type': 'number', 'story': 'AI Productivity', 'quote': 'teams of two or three people'}


def check(ctx):
    return ctx.require('mollick', r'a few teams of two or three people have quietly become')


if __name__ == '__main__':
    run_cli(CLAIM, check)
