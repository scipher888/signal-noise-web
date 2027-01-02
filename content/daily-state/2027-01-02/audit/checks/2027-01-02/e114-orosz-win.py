import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e114-orosz-win', 'artifact': 'episode', 'type': 'opinion', 'story': 'Closed AI harnesses commentary', 'quote': 'Gergely Orosz and the developers demanding auditable tools hold the winning hand'}


def check(ctx):
    return ctx.need(None, None, 'Editorial judgment about who has the stronger argument.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
