import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-jupiter-light-paths', 'artifact': 'episode', 'type': 'number', 'story': 'GPT-Ada showcase', 'quote': 'over twelve million light paths for lightning on Jupiter'}


def check(ctx):
    return ctx.require('openai', r'Send a space station falling through Jupiter’s clouds', r'calculated more than 12 million simulated light paths to render how the lightning illuminated the clouds')


if __name__ == '__main__':
    run_cli(CLAIM, check)
