import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-information-scoop', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok distillation', 'quote': 'commentators note The Information broke distillation months ago'}


def check(ctx):
    return ctx.require('houseofyogi', r'The Information broke the Claude distillation story nearly seven .*months ago', note='One supplied commentator makes this claim; the original report is not supplied.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
