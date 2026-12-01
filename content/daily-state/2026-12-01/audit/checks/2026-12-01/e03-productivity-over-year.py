import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-productivity-over-year', 'artifact': 'episode', 'type': 'comparison', 'story': 'AI Productivity', 'quote': 'quietly become ten to a hundred times more productive than a year ago'}


def check(ctx):
    return ctx.require('mollick', r'have quietly become ten to a hundred times more productive with AI than they were even a year ago')


if __name__ == '__main__':
    run_cli(CLAIM, check)
