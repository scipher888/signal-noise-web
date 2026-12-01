import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-more-than-twenty', 'artifact': 'takeaways', 'type': 'number', 'story': 'AI in multiplayer firms', 'quote': 'more than twenty teams'}


def check(ctx):
    return ctx.require('mollick', r'placed an AI teammate on more than 20 real teams', note='This verifies the study’s deployment count, not a count of teams with failures.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
