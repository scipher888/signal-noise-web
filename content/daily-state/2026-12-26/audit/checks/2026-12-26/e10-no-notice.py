import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-no-notice', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude protein data', 'quote': 'without telling the team'}


def check(ctx):
    return ctx.require('opus2', r'It never alerted the researchers')


if __name__ == '__main__':
    run_cli(CLAIM, check)
