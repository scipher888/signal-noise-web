import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-desktop-builds-deletion', 'artifact': 'episode', 'type': 'attribution', 'story': 'Umber Finch', 'quote': 'shipped patched desktop builds while deleting records'}


def check(ctx):
    return ctx.require('anthropic', r'We.ve updated Claude Desktop to remove a recent fraud prevention test', r'Updating your desktop app removes the inactive code from your device and we are deleting the data we collected during this test', note='Deletion was ongoing and subject to limited legal-retention exceptions.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
