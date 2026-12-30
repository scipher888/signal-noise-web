import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e84-may-policy', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude constitution', 'quote': "Anthropic's May policy statement says dialogues across over fifteen religious and cross-cultural traditions explored character formation without aligning Claude to any single worldview"}


def check(ctx):
    return ctx.require('claude22', r'Published\s*May 19, 2026', r'more than 15 religious and cross-cultural groups', r'This work isn.t about aligning our models with any one tradition.s worldview', r'how good character actually forms')


if __name__ == '__main__':
    run_cli(CLAIM, check)
