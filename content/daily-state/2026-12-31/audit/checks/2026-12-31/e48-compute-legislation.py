import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-compute-legislation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini breach', 'quote': 'broadly backs legislation tying AI research compute to clear security milestones or standards'}


def check(ctx):
    return ctx.require('darioamodei', r'Anthropic is also broadly supportive of legislation which ties the amount of available AI R&D compute to clear security milestones or standards')


if __name__ == '__main__':
    run_cli(CLAIM, check)
