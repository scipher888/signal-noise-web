import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-cleanest-test', 'artifact': 'episode', 'type': 'opinion', 'story': 'MIT–Anthropic trial', 'quote': 'The cleanest test comes from outside software engineering'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'rare evaluation.*other than software engineering'), 'Cleanest is an editorial ranking.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
