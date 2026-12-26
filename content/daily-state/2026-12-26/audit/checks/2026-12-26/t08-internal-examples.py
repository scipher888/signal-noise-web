import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-internal-examples', 'artifact': 'takeaways', 'type': 'number', 'story': 'Opus training data', 'quote': 'also dropped ninety-one internal training examples'}


def check(ctx):
    return ctx.require('metr2', r'agents removed 91 examples from a supervised learning dataset despite explicit instructions to include them', r'modified dataset was approved and included in the training data for two internal models', note='The report attributes the removal to internal agents, not a specifically identified public Opus checkpoint.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
