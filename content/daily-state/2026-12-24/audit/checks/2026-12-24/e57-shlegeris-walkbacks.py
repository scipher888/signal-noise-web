import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e57-shlegeris-walkbacks', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR audit', 'quote': "Shlegeris stressed two walkbacks from Anthropic's August risk report"}


def check(ctx):
    return ctx.require('metr', r'Buck Shlegeris', r'The August Risk Report said that for subtler alignment issues', r'The August report said that Anthropic doesn’t directly train against its monitors', r'Both of these walkbacks substantially weaken the argument')


if __name__ == '__main__':
    run_cli(CLAIM, check)
