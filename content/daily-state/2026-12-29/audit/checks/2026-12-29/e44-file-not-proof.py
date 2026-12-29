import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-file-not-proof', 'artifact': 'episode', 'type': 'attribution', 'story': 'Umber Finch', 'quote': 'noted an Umber Finch file on disk does not prove collection'}


def check(ctx):
    return ctx.require('anthropic', r'If I see a file named Umber Finch', r'Having this file on your computer does not mean that the device check ran or that any data was collected')


if __name__ == '__main__':
    run_cli(CLAIM, check)
