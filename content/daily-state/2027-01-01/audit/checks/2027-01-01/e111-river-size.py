import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e111-river-size', 'artifact': 'episode', 'type': 'number', 'story': 'River one', 'quote': 'a two point six six trillion parameter Mixture of Experts model'}


def check(ctx):
    return ctx.require('spacexsi2', r'River-1-Base, a 2\.66T-parameter MoE base model')


if __name__ == '__main__':
    run_cli(CLAIM, check)
