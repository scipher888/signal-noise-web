import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e90-computing-history', 'artifact': 'episode', 'type': 'attribution', 'story': 'Mistral Discovery', 'quote': 'open-source compilers and Linux reshaped computing'}


def check(ctx):
    return ctx.require('mistral', r'(?:open-source compilers.*Linux|Linux.*open-source compilers).*reshaped computing')


if __name__ == '__main__':
    run_cli(CLAIM, check)
