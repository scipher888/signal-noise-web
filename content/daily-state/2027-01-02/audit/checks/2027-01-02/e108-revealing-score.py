import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e108-revealing-score', 'artifact': 'episode', 'type': 'opinion', 'story': 'Ajax and Odysseus commentary', 'quote': 'The most revealing number is not the final score'}


def check(ctx):
    return ctx.need(None, None, 'Editorial judgment about which result matters most.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
