import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-two-techniques', 'artifact': 'episode', 'type': 'number', 'story': 'PocketRL', 'quote': 'Two engineering tricks drive the drop'}


def check(ctx):
    return ctx.require('pocketrl', r'PocketRL combines two ideas', r'Together, these methods reduce memory use for training a 7B model by 84%')


if __name__ == '__main__':
    run_cli(CLAIM, check)
