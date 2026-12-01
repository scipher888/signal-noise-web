import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-department-friction', 'artifact': 'episode', 'type': 'comparison', 'story': 'AI Productivity', 'quote': 'instead of lifting the whole business, those tiny groups are stepping on legal, marketing, engineering, and sales'}


def check(ctx):
    return ctx.require('mollick', r'stepping on the toes of legal, marketing, engineering, and sales', r'rather than sparking a company-wide productivity boom, these tiny teams are causing tremendous organizational strain')


if __name__ == '__main__':
    run_cli(CLAIM, check)
