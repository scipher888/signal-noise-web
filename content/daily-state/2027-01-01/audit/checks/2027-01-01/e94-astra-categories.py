import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e94-astra-categories', 'artifact': 'episode', 'type': 'number', 'story': 'Grok five', 'quote': 'Astra won three of four categories'}


def check(ctx):
    return ctx.require('spacexsi2', r'Astra won 3 of 4 categories')


if __name__ == '__main__':
    run_cli(CLAIM, check)
