import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-post-deletion-allegation', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic privacy', 'quote': 'alleged post-deletion requests'}


def check(ctx):
    return ctx.require('framing', r'corroborates Sift beacon structure but not @tony_davis_x.s separate post-deletion claim')


if __name__ == '__main__':
    run_cli(CLAIM, check)
