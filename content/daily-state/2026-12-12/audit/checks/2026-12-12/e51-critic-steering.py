import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-critic-steering', 'artifact': 'episode', 'type': 'attribution', 'story': 'Developer reactions', 'quote': 'critics argued it loses track of goals without heavy steering'}


def check(ctx):
    return ctx.require('theaidesk_', r'You have to constantly steer it', r'Astra just keeps losing track of what you.re trying to accomplish', note='Documents one critic’s firsthand account; it is not a measured general failure rate.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
