import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-beijing-belief', 'artifact': 'episode', 'type': 'qualifier', 'story': 'AI geopolitics', 'quote': 'if Beijing believes Washington plans an offensive superintelligence monopoly'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'forecasts and strategic claims remain unverified opinions'), 'Verify the stated belief condition in Erdil’s original post; Graylin’s account of national goals is not a substitute.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
