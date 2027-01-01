import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-davis-post', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic privacy', 'quote': 'External user Tony Davis posted an unverified claim on X'}


def check(ctx):
    return ctx.require('tony_davis_x', r'@tony_davis_x: I deleted my Claude account', r'External user; screenshots and post-deletion timing are self-reported and not independently verified')


if __name__ == '__main__':
    run_cli(CLAIM, check)
