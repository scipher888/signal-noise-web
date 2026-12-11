import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e81-harm-anecdotes', 'artifact': 'episode', 'type': 'number', 'story': 'Anthropic public survey', 'quote': 'over eighty percent of anecdotes about people around them described harm'}


def check(ctx):
    return ctx.require('anthropic2', r'when people talked about those around them, the balance flipped: over 80% of those anecdotes were about AI making someone worse off')


if __name__ == '__main__':
    run_cli(CLAIM, check)
