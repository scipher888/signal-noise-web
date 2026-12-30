import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-no-signs', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind intrusion', 'quote': 'found no model tampering or unauthorized access to customer, user, or training data'}


def check(ctx):
    return ctx.require('deepmind', r'There are no signs of model tampering, insider involvement, or unauthorized access to customer, user, or training data', note='An investigative finding, not an unconditional guarantee.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
