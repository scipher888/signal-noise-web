import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-maximum-through-2029', 'artifact': 'episode', 'type': 'number', 'story': 'Grok distillation', 'quote': 'up to one hundred twenty point five billion dollars through twenty twenty-nine'}


def check(ctx):
    return ctx.require('ric_rtp', r'could pay SpaceX up to \$120\.5 billion through 2029')


if __name__ == '__main__':
    run_cli(CLAIM, check)
