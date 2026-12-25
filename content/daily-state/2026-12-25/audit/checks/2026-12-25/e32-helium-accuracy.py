import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-helium-accuracy', 'artifact': 'episode', 'type': 'comparison', 'story': 'DeepMind medical preprint', 'quote': 'Helium matched Opus five point five'}


def check(ctx):
    return ctx.require('gemini42', r'Helium matched Opus 5\.5.s accuracy')


if __name__ == '__main__':
    run_cli(CLAIM, check)
