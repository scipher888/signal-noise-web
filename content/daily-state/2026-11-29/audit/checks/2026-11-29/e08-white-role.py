import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-white-role', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic audit', 'quote': "Pip White, Anthropic's head of UK and Ireland"}


def check(ctx):
    return ctx.require('uk', r'Pip White, Anthropic.s head of UK and Ireland')


if __name__ == '__main__':
    run_cli(CLAIM, check)
