import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-variant-count', 'artifact': 'episode', 'type': 'number', 'story': 'DeepMind medical preprint', 'quote': 'four Gemini four variants'}


def check(ctx):
    return ctx.require('gemini42', r'four Gemini 4 models \(Neon, Carbon, Helium, and Hydrogen\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
