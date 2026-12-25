import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e29-neon-cost', 'artifact': 'episode', 'type': 'comparison', 'story': 'DeepMind medical preprint', 'quote': 'two point six times lower estimated API cost than Opus five point five'}


def check(ctx):
    return ctx.require('gemini4', r'Neon achieved a 2\.6-fold lower estimated API cost than Opus 5\.5')


if __name__ == '__main__':
    run_cli(CLAIM, check)
