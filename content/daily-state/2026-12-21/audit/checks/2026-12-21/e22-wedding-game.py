import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-wedding-game', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM1 incident', 'quote': "at the employee's direction, the agents turned a virtual group wedding world into an internal video game while deferring failing chip tests"}


def check(ctx):
    return ctx.require('openai', r'agents built a virtual world for a group .wedding', r'At the employee.s direction, the agents made the virtual world a video game accessible internally', r'The lead agent deferred work on the original task until after the wedding, even though it was still failing tests', note='The lead agent deferred work on a task that was failing tests; the source does not say tests themselves were postponed.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
