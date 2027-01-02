import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e106-open-source-win', 'artifact': 'episode', 'type': 'opinion', 'story': 'Ajax and Odysseus commentary', 'quote': 'the open-source ecosystem clearly takes the real win here'}


def check(ctx):
    return ctx.need(None, None, 'Editorial judgment about the winner.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
