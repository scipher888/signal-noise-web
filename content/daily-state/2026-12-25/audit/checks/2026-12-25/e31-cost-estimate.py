import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-cost-estimate', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepMind medical preprint', 'quote': 'estimated API cost'}


def check(ctx):
    return ctx.require('gemini4', r'Neon achieved a 2\.6-fold lower estimated API cost')


if __name__ == '__main__':
    run_cli(CLAIM, check)
