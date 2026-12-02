import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-comparison-cost-range', 'artifact': 'episode', 'type': 'number', 'story': 'PocketRL', 'quote': 'fifty-four to over a thousand dollars to train'}


def check(ctx):
    return ctx.require('singularityhack', r'other released 7B RL models.*far lower cost \(\$4\.71 vs \$54[–—-]\$1077\)', note='This is the training-cost comparison reported by Grok.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
