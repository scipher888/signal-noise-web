import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-participant-or-infrastructure', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Multiplayer AI', 'quote': 'depending on whether AI acts as a participant or shared infrastructure'}


def check(ctx):
    return ctx.require('mollick', r'does it join the work as a participant, taking on a role that might otherwise belong to a person or team, or does it become shared infrastructure')


if __name__ == '__main__':
    run_cli(CLAIM, check)
