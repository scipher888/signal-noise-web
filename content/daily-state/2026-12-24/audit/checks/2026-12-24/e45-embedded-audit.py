import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-embedded-audit', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR audit', 'quote': "commentators dissected new operational details from METR's embedded audit of Anthropic"}


def check(ctx):
    return ctx.require('metr', r'METR released their reports on the state of alignment and control at Anthropic', r'report really showcases the value of embedded assessment', r'give general background on how AIs are used at Anthropic')


if __name__ == '__main__':
    run_cli(CLAIM, check)
