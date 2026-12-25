import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e65-amy-engagement', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic notes', 'quote': 'post by X account Amy drew over thirteen hundred likes'}


def check(ctx):
    q = ctx.find('amy787', r'@Amy787: Anthropic steals')
    return ctx.need('amy787', q, 'The snapshot identifies the account but does not show a like count.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
