import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-headphone-figures', 'artifact': 'episode', 'type': 'comparison', 'story': 'Nvidia strategy', 'quote': 'like twenty-dollar headphones matching ninety-five percent of three-hundred-dollar ones'}


def check(ctx):
    return ctx.require('blackmambamilli', r'\$20 headphones that do 95% of what the \$300 ones do', note='The figures are part of an analogy, not test results.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
