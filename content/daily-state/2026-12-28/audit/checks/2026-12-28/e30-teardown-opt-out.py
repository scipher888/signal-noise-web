import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e30-teardown-opt-out', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude Desktop device check', 'quote': "relaying the teardown's finding that no official opt-out toggle exists"}


def check(ctx):
    return ctx.require('bobopig57', r'the public teardown found no official toggle to disable Umber Finch itself')


if __name__ == '__main__':
    run_cli(CLAIM, check)
