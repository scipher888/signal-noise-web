import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e83-kretschmann', 'artifact': 'episode', 'type': 'attribution', 'story': 'Graczyk oversight clash', 'quote': 'software engineer Mark Kretschmann asked how an AI can be held accountable'}


def check(ctx):
    return ctx.require('anthropic2', r'Software engineer Mark Kretschmann.*a cop who unlawfully shoots someone can go to prison', r'What exactly are we going to do with Claude\?', r'Roll it back to a previous checkpoint\?')


if __name__ == '__main__':
    run_cli(CLAIM, check)
