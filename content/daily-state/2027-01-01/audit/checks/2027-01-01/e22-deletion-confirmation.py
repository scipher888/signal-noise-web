import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-deletion-confirmation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic privacy', 'quote': 'Anthropic confirmed deleting his Claude account and data in September'}


def check(ctx):
    return ctx.require('tony_davis_x', r'I deleted my Claude account and data in September', r'Anthropic confirmed it', note='This supports only Davis’s account, not an independently sourced confirmation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
