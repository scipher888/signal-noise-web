import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't18-desktop-patches-shipped', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Umber Finch fraud test', 'quote': 'shipping patched desktop builds'}


def check(ctx):
    return ctx.require('anthropic', r'We.ve updated Claude Desktop to remove a recent fraud prevention test', r'Version 20\.3155\.2 on the .stable. release channel')


if __name__ == '__main__':
    run_cli(CLAIM, check)
