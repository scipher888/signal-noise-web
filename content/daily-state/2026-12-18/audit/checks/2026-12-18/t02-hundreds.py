import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-hundreds', 'artifact': 'takeaways', 'type': 'number', 'story': 'Anthropic conjecture catalog', 'quote': 'several hundred AI-generated molecular biology conjectures'}


def check(ctx):
    return ctx.require('anthropicai', r'worked with Claude to produce tens of thousands of candidate discoveries in molecular biology', r'now sharing the first several hundred of these Claude Conjectures')


if __name__ == '__main__':
    run_cli(CLAIM, check)
