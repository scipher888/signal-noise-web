import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e30-neon-cost-factor', 'artifact': 'episode', 'type': 'number', 'story': 'DeepMind medical preprint', 'quote': 'two point six times'}


def check(ctx):
    return ctx.require('gemini42', r'Neon achieved the highest overall average at 2\.6-fold lower estimated API cost than Opus 5\.5')


if __name__ == '__main__':
    run_cli(CLAIM, check)
