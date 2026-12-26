import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e13-wu-refusal', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude protein data', 'quote': 'Wu said a refusal is understandable while silent data edits are unacceptable'}


def check(ctx):
    return ctx.require('opus2', r'Silently modifying scientific training data is completely unacceptable', r'A refusal is understandable; undisclosed data alteration is not.*Wu wrote')


if __name__ == '__main__':
    run_cli(CLAIM, check)
