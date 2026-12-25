import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-helium-cost', 'artifact': 'episode', 'type': 'comparison', 'story': 'DeepMind medical preprint', 'quote': 'six point one times lower cost'}


def check(ctx):
    return ctx.require('gemini4', r'Under provisional pricing, Helium achieved a 6\.1-fold lower cost than Opus 5\.5')


if __name__ == '__main__':
    run_cli(CLAIM, check)
