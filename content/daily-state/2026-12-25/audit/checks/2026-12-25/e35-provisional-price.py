import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-provisional-price', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepMind medical preprint', 'quote': 'on provisional pricing'}


def check(ctx):
    return ctx.require('gemini4', r'Helium uses provisional Gemini 4 Hydrogen-tier pricing')


if __name__ == '__main__':
    run_cli(CLAIM, check)
