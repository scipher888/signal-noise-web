import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-scientist', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini Titanium', 'quote': 'scientist Raluca Ada Popa'}


def check(ctx):
    return ctx.require('gemini', r'Raluca Ada Popa\s+Distinguished Research Scientist, Google DeepMind')


if __name__ == '__main__':
    run_cli(CLAIM, check)
