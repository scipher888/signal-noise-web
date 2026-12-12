import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-testing-duration', 'artifact': 'episode', 'type': 'number', 'story': 'Persistent mode', 'quote': 'up to twenty-four hours to test and refine its own work'}


def check(ctx):
    return ctx.require('openai2', r'Astra can work for up to 24 hours to work on complex tasks', r'Persistent reasoning is especially useful for tasks where the model can evaluate its own progress, such as refining a design, resolving scheduling conflicts, or testing a solution')


if __name__ == '__main__':
    run_cli(CLAIM, check)
