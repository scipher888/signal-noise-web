import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-microscope-teams', 'artifact': 'episode', 'type': 'number', 'story': 'Agent scaling', 'quote': 'up to thirty-two agents ran lab microscopes'}


def check(ctx):
    return ctx.require('anthropic', r'agent teams controlled microscopes to observe objects on slides', r'Microscope observations over time for teams of 1 to 32 agents', note='32 is the team size, not the number of simultaneous operators.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
