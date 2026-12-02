import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e13-seven-billion-memory-cut', 'artifact': 'episode', 'type': 'number', 'story': 'PocketRL', 'quote': 'PocketRL cuts memory use for a seven-billion-parameter model by eighty-four percent'}


def check(ctx):
    return ctx.require('pocketrl', r'reduce memory use for training a 7B model by 84%')


if __name__ == '__main__':
    run_cli(CLAIM, check)
