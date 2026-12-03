import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-no-public-break', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Reaction on X', 'quote': 'no working attack or public break has appeared'}


def check(ctx):
    return ctx.require('binji_x', r'Nobody has shown a working attack, and no break is public', note='Limited to what has been publicly shown.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
