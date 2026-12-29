import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't19-patched-builds', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Umber Finch fraud test', 'quote': 'patched desktop builds'}


def check(ctx):
    return ctx.require('anthropic', r'Updating your desktop app removes the inactive code from your device', r'Version 20\.3155\.2 on the .stable. release channel', r'20\.9373\.0 or higher', r'19\.39161\.8 or higher')


if __name__ == '__main__':
    run_cli(CLAIM, check)
