import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-yesterday', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Closed AI harnesses', 'quote': "Following yesterday's reports"}


def check(ctx):
    return ctx.need('closed', ctx.find('closed', r'Jan 1, 2027, 4:56 PM UTC'), 'Identify which reports are meant and compare their publication dates with the episode date.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
