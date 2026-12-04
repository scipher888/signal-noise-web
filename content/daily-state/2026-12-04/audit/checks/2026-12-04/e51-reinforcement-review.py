import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-reinforcement-review', 'artifact': 'episode', 'type': 'attribution', 'story': 'Crashtral', 'quote': 'reviews proposed reinforcements'}


def check(ctx):
    return ctx.require('mistral', r'Vibe identified a weak point.*proposed reinforcements, and engineers compared the reinforced design with the original')


if __name__ == '__main__':
    run_cli(CLAIM, check)
