import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e143-tomorrow', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Episode framing', 'quote': 'we will see you tomorrow'}


def check(ctx):
    return ctx.need(None, None, 'A sign-off or scheduling promise; no production schedule is supplied.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
