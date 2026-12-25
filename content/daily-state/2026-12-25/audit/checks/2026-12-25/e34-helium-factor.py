import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-helium-factor', 'artifact': 'episode', 'type': 'number', 'story': 'DeepMind medical preprint', 'quote': 'six point one times'}


def check(ctx):
    return ctx.require('gemini42', r'Helium matched Opus 5\.5.s accuracy at 6\.1-fold lower cost')


if __name__ == '__main__':
    run_cli(CLAIM, check)
