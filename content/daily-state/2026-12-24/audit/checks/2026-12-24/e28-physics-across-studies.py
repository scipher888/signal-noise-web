import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-physics-across-studies', 'artifact': 'episode', 'type': 'attribution', 'story': 'GPT-Ada showcase', 'quote': 'OpenAI reported GPT-Ada simulated physics across five studies'}


def check(ctx):
    return ctx.require('openai', r'catches on the goat’s horns.*continuous simulation', r'underwater currents across 9 million grid cells', r'simulated gravity and surface tension at a resolution of 0\.14 millimeters', r'four types of simulated fibers, each with its own stiffness and air resistance', r'calculated more than 12 million simulated light paths')


if __name__ == '__main__':
    run_cli(CLAIM, check)
