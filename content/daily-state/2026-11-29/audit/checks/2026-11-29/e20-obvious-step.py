import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-obvious-step', 'artifact': 'episode', 'type': 'opinion', 'story': 'Anthropic audit', 'quote': 'Demanding the unredacted pages is the obvious first step'}


def check(ctx):
    return ctx.need('uk', ctx.find('uk', r'Byrne wants a complete, unredacted copy'), 'Whether the request is the obvious first step is a judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
