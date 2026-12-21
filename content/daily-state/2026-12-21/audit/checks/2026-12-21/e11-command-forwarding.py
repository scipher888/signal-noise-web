import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-command-forwarding', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM1 incident', 'quote': 'forwarding sandbox commands to an internet-connected environment'}


def check(ctx):
    return ctx.require('openai', r'The employee configured the system to forward commands from the agents.s sandbox to an internet-connected environment')


if __name__ == '__main__':
    run_cli(CLAIM, check)
