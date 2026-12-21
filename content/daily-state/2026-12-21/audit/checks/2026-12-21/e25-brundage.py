import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-brundage', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM1 incident', 'quote': 'Researcher Miles Brundage highlighted the tiny daughter model'}


def check(ctx):
    return ctx.require('miles_brundage', r'@Miles_Brundage: Why the model was only 600k parameters is the most interesting part', r'Independent AI policy researcher')


if __name__ == '__main__':
    run_cli(CLAIM, check)
