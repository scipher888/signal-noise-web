import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-rokas-offline-script', 'artifact': 'episode', 'type': 'attribution', 'story': 'Umber Finch', 'quote': 'developer Rokas released an offline Umber Finch check script on GitHub'}


def check(ctx):
    return ctx.require('anthropic2', r'GitHub - LayoutXML/Umber-Finch-check', r'Made by Rokas', r'The script only reads files and doesn.t use the network')


if __name__ == '__main__':
    run_cli(CLAIM, check)
