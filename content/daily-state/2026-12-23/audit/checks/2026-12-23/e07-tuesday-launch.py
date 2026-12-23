import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-tuesday-launch', 'artifact': 'episode', 'type': 'attribution', 'story': 'Mistral Discovery', 'quote': 'Mistral announced Mistral Discovery on Tuesday'}


def check(ctx):
    return ctx.require('mistral', r'December 22, 2026', r'Today, we are announcing Mistral Discovery', note='December 22, 2026 was Tuesday.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
