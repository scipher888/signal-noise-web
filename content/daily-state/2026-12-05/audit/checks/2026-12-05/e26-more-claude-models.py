import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-more-claude-models', 'artifact': 'episode', 'type': 'comparison', 'story': 'Compute thresholds', 'quote': 'even though it would cover more of Claude'}


def check(ctx):
    return ctx.require('sam_mccandlish', r'a lower threshold would newly cover more of our models', note='This is the company’s estimate in the context of its own efficiency claim.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
