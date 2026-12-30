import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-weights-depreciation', 'artifact': 'episode', 'type': 'comparison', 'story': 'DeepMind intrusion', 'quote': 'any stolen weights lose value daily as open-weight models improve'}


def check(ctx):
    return ctx.support_or_contradict('ramez', r'\bany stolen weights\b.*decline in value every day', r'The Google model weights that were stolen \(presuming that.s what was taken\) decline in value every day', 'The post addresses the presumed Google weights, not every stolen checkpoint.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
