import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e73-offline-mobile', 'artifact': 'episode', 'type': 'qualifier', 'story': 'MedGemma 2', 'quote': 'run completely offline on phones and tablets'}


def check(ctx):
    return ctx.require('medgemma', r'Android & iOS phones, tablets, desktops', r'To build and test offline mobile & desktop applications across Android, iOS, and desktop', note='Support is for local E4B inference; connected tools may still require a network.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
