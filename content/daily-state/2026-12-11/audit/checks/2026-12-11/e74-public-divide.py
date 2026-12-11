import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e74-public-divide', 'artifact': 'episode', 'type': 'opinion', 'story': 'Anthropic public survey', 'quote': 'That divide between direct experience and wider unease shows up in the public too.'}


def check(ctx):
    return ctx.need('anthropic2', ctx.find('anthropic2', r'when talking about those around them, they were overwhelmingly negative'), 'The analogy to the preceding story is editorial.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
