import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e41-code-breadth', 'artifact': 'episode', 'type': 'comparison', 'story': 'Umber Finch', 'quote': 'the code was broader than needed'}


def check(ctx):
    return ctx.require('anthropic', r'this code was broader than the test required, and could have allowed for access to data that we did not collect')


if __name__ == '__main__':
    run_cli(CLAIM, check)
