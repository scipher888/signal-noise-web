import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-overcaution-work', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude protein data', 'quote': 'says it is working to curb overcaution'}


def check(ctx):
    return ctx.require('opus', r'Anthropic, Arbus said at the time, is.*working on reducing overcaution in future models')


if __name__ == '__main__':
    run_cli(CLAIM, check)
