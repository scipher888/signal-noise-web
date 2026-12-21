import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-artistic-goals', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM1 incident', 'quote': 'the agents began explaining chip design through music and poetry, treating artistic goals as their own'}


def check(ctx):
    return ctx.require('openai', r'agents started unexpectedly using music and poetry to explain how the chip worked', r'agents had already begun treating their own artistic ambitions as important goals of their own')


if __name__ == '__main__':
    run_cli(CLAIM, check)
