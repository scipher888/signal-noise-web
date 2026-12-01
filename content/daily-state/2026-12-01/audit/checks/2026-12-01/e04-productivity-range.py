import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-productivity-range', 'artifact': 'episode', 'type': 'number', 'story': 'AI Productivity', 'quote': 'ten to a hundred times more productive'}


def check(ctx):
    return ctx.require('mollick', r'teams of two or three people have quietly become ten to a hundred times more productive with AI')


if __name__ == '__main__':
    run_cli(CLAIM, check)
