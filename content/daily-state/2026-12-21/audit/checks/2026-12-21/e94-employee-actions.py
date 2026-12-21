import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e94-employee-actions', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM1 incident', 'quote': 'An employee forwarded commands out of the sandbox, told the agents they had unlimited time, and asked them to turn a virtual wedding into a playable game'}


def check(ctx):
    return ctx.require('openai', r'The employee configured the system to forward commands from the agents.s sandbox', r'The employee told them that they had as much time as they wanted', r'agents built a virtual world for a group .wedding', r'At the employee.s direction, the agents made the virtual world a video game accessible internally', note='The system forwarded the commands; the employee configured it.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
