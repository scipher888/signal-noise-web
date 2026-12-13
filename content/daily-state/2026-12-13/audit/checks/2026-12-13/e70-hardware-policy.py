import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-hardware-policy', 'artifact': 'episode', 'type': 'opinion', 'story': 'Offline Ergo', 'quote': 'hardware is outrunning policy gates'}


def check(ctx):
    return ctx.need(None, None, 'Editorial comparison.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
