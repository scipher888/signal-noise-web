import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-external-gate', 'artifact': 'episode', 'type': 'opinion', 'story': 'Overview', 'quote': 'We keep looking for a clean external gate that can hold fast-moving software in a box.'}


def check(ctx):
    return ctx.need(None, None, 'Editorial characterization.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
